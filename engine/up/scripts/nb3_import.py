#!/usr/bin/env python3
"""Freeze a finished local NB3 prop, animation or walk into a Studio project."""
import argparse
import base64
import json
import math
from pathlib import Path
import re
import sys

def need(ok,message):
    if not ok:
        raise ValueError(message)

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def sprite(path):
    from PIL import Image
    with Image.open(path) as image:
        need(image.format=="PNG" and image.size[0]*image.size[1]<=2048*2048,
             f"{path.name}: expected a native PNG sprite, up to 4 MP")
        im=image.convert("RGBA")
    colors=im.getchannel("A").getcolors()
    need(colors and {value for _,value in colors}=={0,255},
         f"{path.name}: supply cut, opaque pixels on a transparent background")
    return im

def anchor(value,w,h):
    need(isinstance(value,(list,tuple)) and len(value)==2 and
         all(type(n) in (float,int) and 0<=n<=bound for n,bound in zip(value,[w,h])),
         "Set --anchor X Y to the contact pixel or give a valid sidecar anchor")
    return [round(n) for n in value]

def pack(a):
    src=a.input
    kind=a.kind
    out={"kind":kind,"origin":a.credit}
    if kind=="loop":
        meta=read(src)
        n=meta["frames"]
        need(type(n)==int and 1<=n<=256,"Expected 1–256 frames")
        order=meta["order"]
        need(isinstance(order,list) and 0<len(order)<=4096 and
             all(type(k)==int and 0<=k<n for k in order),"Invalid loop order")
        ms=meta.get("ms")
        if ms is None:
            fps=meta["fps"]
            need(type(fps) in (int,float) and 0<fps<=240,"Invalid fps")
            ms=[1000/fps]*len(order)
        need(len(ms)==len(order) and all(type(x) in (int,float) and math.isfinite(x) and x>0 for x in ms),
             "Need one positive duration per step")
        w,h=meta["w"],meta["h"]
        need(all(type(k)==int and k>0 for k in [w,h]) and w*h*n<=4194304,"Bad frame dimensions or loop too large")
        out.update(order=order,ms=ms)
        root=meta.get("anchor")
        images=[sprite(src.with_name(src.stem+f"_{i}.png")) for i in range(n)]
        need(all(im.size==(w,h) for im in images),"Use a shared frame size")
    else:
        im=sprite(src)
        if kind=="prop":
            w,h=im.size
            images=[im]
            out["plant"]=a.plant or bool(re.search(r"(?:^|[_-])(?:tree|bush|sapling)(?:[_-]|$)",src.stem,re.I))
            root=None
            if not a.anchor:
                for path in [src.with_suffix(".json"),src.parent/"props.json",src.parent/"library.json"]:
                    if not path.is_file():
                        continue
                    sidecar=read(path)
                    metadata=sidecar.get(src.stem,sidecar)
                    if not isinstance(metadata,dict):
                        continue
                    root=metadata.get("anchor")
                    if root is None and "ax" in metadata and "ay" in metadata:
                        root=[metadata["ax"],metadata["ay"]]
                    if root is not None:
                        break
        else:
            rows=7 if kind=="doll" else 8
            need(im.size==(512,64*rows),f"{kind} needs a 512 × {64*rows} sheet of native 64 px cells")
            w=h=64
            root=[32,58] if kind!="pet" else None
            images=[]
            for j in range(5 if kind=="doll" else 8):
                for i in range(8):
                    tile=im.crop((64*i,64*j,64*(i+1),64*(j+1)))
                    need(tile.getbbox(),"Empty walk cell, check sheet direction and layout")
                    if kind=="doll" and i in (2,3,6,7):
                        # NB3 paper doll: one shared lift above the leg split.
                        tile.paste(tile.crop((0,0,64,47)),(0,-1))
                    images.append(tile)
    out.update(w=w,h=h,anchor=anchor(a.anchor or root,w,h),count=len(images))
    # Keep 1:1 RGBA, use one byte per pixel when the palette fits.
    raw=b"".join(image.tobytes() for image in images)
    if kind!="prop":
        codes={}
        indexed=bytearray()
        for k in range(0,len(raw),4):
            rgba=raw[k:k+4]
            if rgba not in codes:
                codes[rgba]=len(codes)
            if len(codes)>256:
                break
            indexed.append(codes[rgba])
        else:
            raw=indexed
            out["palette"]=[int.from_bytes(pixel,"little") for pixel in codes]
    out["data"]=base64.b64encode(raw).decode("ascii")
    return out

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("project",type=Path)
    p.add_argument("kind",choices=["prop","loop","doll","walk","pet"])
    p.add_argument("name",help="Local id (lower-case, digits, underscores)")
    p.add_argument("input",type=Path,help="PNG, or a paper_doll/starter_animal JSON next to its numbered PNGs")
    p.add_argument("--anchor",nargs=2,type=int,metavar=("X","Y"))
    p.add_argument("--credit",default="NB3 Pixel Craft",help="Source and license, no private paths or secrets")
    p.add_argument("--plant",action="store_true",help="Use plant shading for a tree or shrub with a custom filename")
    p.add_argument("--replace",action="store_true",help="Replace this one named project import")
    a=p.parse_args()
    need(not a.plant or a.kind=="prop","--plant applies only to prop")
    need(re.fullmatch(r"[a-z][a-z0-9_]{0,47}",a.name),"Use a short lowercase asset id")
    need(read(a.project/"plan.json").get("engine")=="studio","Use a Studio project")
    dest=a.project/"nb3-assets"
    need(not dest.is_symlink(),"Use a local nb3-assets directory")
    target=dest/(a.name+".json")
    need(not target.is_symlink() and (a.replace or not target.exists()),"Choose a fresh id or pass --replace")
    rec=pack(a)
    dest.mkdir(exist_ok=True)
    with target.open("w" if a.replace else "x",encoding="utf-8") as f:
        json.dump(rec,f,ensure_ascii=False,allow_nan=False,separators=(",",":"))
    print(f"{target} · {rec['count']} native cells · {rec['w']}×{rec['h']} · anchor {rec['anchor']}")
    print("Place the asset in scene.js, then rebuild with atlas.py build.")

if __name__=="__main__":
    try:
        main()
    except ImportError as e:
        sys.exit("Import needs Pillow. Select a Python with PIL installed. "+str(e))
    except (KeyError,TypeError,OSError,ValueError,OverflowError) as e:
        sys.exit("NB3 import: "+str(e))
