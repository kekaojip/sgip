#!/usr/bin/env python3
"""Optional local builder and geography linter. Only the Python standard library is needed."""
import argparse
import json
import math
import shutil
import sys
import subprocess
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "block"
MODULES = ["pixel", "people", "trees", "vehicles", "buildings", "scene", "atlas"]
STUDIO = TEMPLATE.parent / "studio"
LAYERS = "art pixel people trees buildings vehicles streets doors water depth wildlife cruise spill district scene world engine routes controls".split()
DEFAULT_AXES = [[1, -1], [-1, -1]]

def read(path):
    return path.read_text(encoding="utf-8")

def need(test, message):
    if not test:
        raise ValueError(message)

def number(v):
    return type(v) in (int, float) and math.isfinite(v)

def vec(v, n):
    return isinstance(v, list) and len(v) == n and all(number(x) for x in v)

def text(v):
    return isinstance(v, str) and bool(v.strip())

def delta(p, q):
    lat, lon = p["geo"]
    y, x = q["geo"]
    dx = ((x - lon + 180) % 360 - 180) * math.cos(math.radians((lat+y)/2))
    return 111195*dx, 111195*(y-lat)

def inspect(plan, project=False):
    need(isinstance(plan, dict), "Use a JSON object")
    places = plan.get("places")
    need(isinstance(places, list) and places, "At least one place is needed")
    axes = plan.get("axes", DEFAULT_AXES)
    need(isinstance(axes, list) and len(axes)==2 and all(vec(v,2) for v in axes),
         "axes must be a 2 by 2 matrix")
    (a,b),(c,d) = axes
    det = a*d-b*c
    need(abs(det)>1e-10, "axes cannot be singular")
    tolerance = plan.get("toleranceM", 15)
    need(number(tolerance) and tolerance>=0, "toleranceM must be nonnegative")
    ids, real, sites, issues = set(), [], set(), []
    for p in places:
        need(isinstance(p, dict) and text(p.get("id")), "Place needs a text id")
        key=p["id"]
        need(key not in ids, "Duplicate id "+key)
        ids.add(key)
        if not project:
            need(text(p.get("name")), key+" needs a name")
            v=p.get("at")
            need(vec(v,3) and v[2]>=0, key+" needs at=[a,b,z] at its base")
            need(tuple(v) not in sites, key+" shares an anchor. Group shared stops or mark distinct entrances")
            sites.add(tuple(v))
            need("aim" not in p or vec(p["aim"],2), key+" needs aim=[dx,dy]")
        if p.get("fiction") is True:
            need("geo" not in p, key+" cannot be both fictional and geolocated")
            continue
        loc=p.get("geo")
        need(vec(loc,2) and abs(loc[0])<=90 and abs(loc[1])<=180, key+" needs geo=[latitude,longitude]")
        real.append(p)
        if not project:
            refs=p.get("sources")
            if not (isinstance(refs,list) and refs and all(text(u) for u in refs) and text(p.get("observed"))):
                issues.append(key+" needs sources and a concrete observed detail")
    if project:
        return real, (a,b,c,d,det)
    count=skipped=0
    for i,p in enumerate(real):
        for q in real[i+1:]:
            da,db = (q["at"][k]-p["at"][k] for k in (0,1))
            for axis,meters,art in zip(("E/W","N/S"),delta(p,q),(a*da+b*db,c*da+d*db)):
                if abs(meters)<=tolerance:
                    skipped+=1
                    continue
                count+=1
                if meters*art <= 0:
                    issues.append(f'{p["id"]} -> {q["id"]} {axis} expected {meters:+.1f} m, artwork {art:+.2f}')
    need(isinstance(plan.get("routes",[]),list), "routes must be a list")
    for s in plan.get("routes",[]):
        need(isinstance(s,dict) and text(s.get("name")),"Route needs a name")
        expected=s.get("expected")
        actual=s.get("stops")
        need(all(isinstance(r,list) and len(r)>=2 and all(text(x) and x in ids for x in r)
                 for r in [expected,actual]),s["name"]+" needs known place ids in stops and expected")
        if expected!=actual:
            issues.append(f'{s["name"]} itinerary {actual} differs from reference {expected}')
    joints=plan.get("joints",[])
    need(isinstance(joints,list), "joints must be a list")
    for j in joints:
        need(isinstance(j,dict) and text(j.get("name")) and vec(j.get("end"),3) and vec(j.get("start"),3),
             "Joint needs name, end and start triples")
        gap=math.dist(j["end"],j["start"])
        tol=j.get("tolerance",1)
        need(number(tol) and tol>=0,"Invalid joint tolerance")
        if gap>tol:
            issues.append(f'{j["name"]} gap {gap:.2f} exceeds {tol}')
    n=len(real)
    print(f"{n} geographic anchors, {len(ids)-n} fictional, {n*(n-1)//2} pairs, {count} axes compared, {skipped} near ties ignored, {len(joints)} joints")
    need(not issues, "\n".join(issues))

def suggest(plan, span, as_plan):
    real, (a,b,c,d,det)=inspect(plan,True)
    need(real and number(span) and span>0,"Need a geographic anchor and positive span")
    offsets=[delta(real[0],p) for p in real]
    centered=[]
    for axis in zip(*offsets):
        mid=(max(axis)+min(axis))/2
        centered.append([v-mid for v in axis])
    points=[((d*x-b*y)/det,(-c*x+a*y)/det) for x,y in zip(*centered)]
    size=max(max(abs(u),abs(v)) for u,v in points) or 1
    proposed={p["id"]:[round(u*span/(2*size)),round(v*span/(2*size)),0]
              for (u,v),p in zip(points,real)}
    if as_plan:
        for p in real:
            coords=proposed[p["id"]]
            if vec(p.get("at"),3):
                coords[2]=p["at"][2]
            p["at"]=coords
    print(json.dumps(plan if as_plan else proposed,ensure_ascii=False,indent=2,allow_nan=False))

def local_art(folder):
    """Previously packed NB3 artwork needs no NB3 installation or Pillow to rebuild."""
    import re
    import base64
    assets={}
    root=folder/"nb3-assets"
    need(not root.is_symlink(), "Use project-local nb3-assets")
    for f in sorted(root.glob("*.json")):
        need(not f.is_symlink() and re.fullmatch(r"[a-z][a-z0-9_]{0,47}",f.stem), "Invalid NB3 import name")
        item=json.loads(read(f))
        error="Invalid NB3 import "+f.name
        need(isinstance(item,dict),error)
        kind=item.get("kind")
        w,h,n=(item.get(k) for k in ("w","h","count"))
        need(all(type(v) is int and v>0 for v in (w,h,n)) and w*h*n<=4194304,error)
        need(vec(item.get("anchor"),2) and all(0<=v<=m for v,m in zip(item["anchor"],(w,h))),error)
        need(kind in ("prop","doll","walk","pet","loop"),error)
        if kind=="loop":
            ms,order=item.get("ms"),item.get("order")
            need(isinstance(ms,list) and isinstance(order,list) and len(ms)==len(order)>0 and
                 all(number(t) and t>0 for t in ms) and all(type(k) is int and 0<=k<n for k in order),error)
        elif kind=="prop":
            need(n==1 and "palette" not in item,error)
        else:
            need(w==h==64 and n==(40 if kind=="doll" else 64),error)
        need(text(item.get("data")),error)
        buf=base64.b64decode(item["data"],validate=True)
        if "palette" in item:
            pal=item["palette"]
            need(isinstance(pal,list) and len(buf)==w*h*n and max(buf)<len(pal)<=256 and
                 all(type(c) is int and 0<=c<=0xffffffff for c in pal),error)
        else:
            need(len(buf)==w*h*n*4,error)
        assets[f.stem]=item
    if not assets:
        return ""
    return ("const ATLAS_NB3="+json.dumps(assets,ensure_ascii=False,allow_nan=False)+";\n"
            +read(Path(__file__).resolve().with_name("nb3-runtime.js"))+"\n")

def build(folder, plan, verify=False):
    inspect(plan)
    need(text(plan.get("title")), "Set title")
    need(vec(plan.get("bounds"),4),"Set bounds=[left,top,width,height]")
    x,y,w,h=plan["bounds"]
    need(all(type(n) is int for n in (x,y,w,h)) and w>0 and h>0 and w*h<=16000000,
         "The in-memory starter needs positive integer dimensions up to 16 MP. Use tiles for larger worlds")
    studio=plan.get("engine")=="studio"
    if studio:
        need(w%512==h%512==0,"Studio bounds width and height must be multiples of 512")
        need(plan.get("start",plan["places"][0]["id"]) in {p["id"] for p in plan["places"]},"Unknown opening stop")
    for p in plan["places"]:
        a,b,z=p["at"]
        dx,dy=p.get("aim",[0,0])
        u,v=a-b,(a+b)/2-z
        need(all(x<=i<x+w and y<=j<y+h for i,j in [(u,v),(u+dx,v+dy)]),
             p["id"]+" lies outside bounds")
    shell=read(folder/"shell.html")
    marker="<!--ATLAS-->"
    need(shell.count(marker)==1,"Expected one atlas marker in shell.html")
    js="const PLAN="+json.dumps(plan,ensure_ascii=False,allow_nan=False)+";\n"
    # Earlier projects do not have a surface module. Keep their build intact.
    modules = list(LAYERS if studio else MODULES)
    if studio and (folder/"road-cars.js").is_file():
        modules.insert(modules.index("vehicles"), "road-cars")
    if not studio and (folder/"atlas-water.js").is_file():
        modules.insert(modules.index("scene"), "atlas-water")
    extra=local_art(folder) if studio else ""
    js+="\n".join((extra if m=="scene" else "")+read(folder/(m+".js")) for m in modules)
    import re
    js=re.sub(r"</script",lambda m:"<\\/"+m.group(0)[2:],js,flags=re.I)
    target=folder/"index.html"
    if target.exists():
        need("<!-- Built by pixel-city-atlas -->" in read(target)[:200],
             "Will not replace an unrelated index.html")
    output=shell.replace(marker,'<script>\n"use strict";\n'+js+'\n</script>')
    if verify:
        need(target.is_file() and read(target)==output,"Missing or stale page. Run build before review.")
        return
    target.write_text(output,encoding="utf-8")
    print(target)

def review(path,plan,release,report):
    """Preflight catches the old destructive sampling pattern, even in custom kits."""
    import re
    import hashlib
    engine=plan.get("engine")
    files=[path/n for n in ("scene.js","atlas.js","engine.js","routes.js","people.js","vehicles.js") if (path/n).is_file()]
    need(files,"No project source files found")
    bad=[]
    for file in files:
        for i,line in enumerate(read(file).splitlines(),1):
            # Look for inverse nearest-neighbour indexing inside sprite readers.
            if (re.search(r'\b(?:pic|pixels|data|pose|buf|image|sprite)\s*\[',line) or line.count("/.")>=2) and re.search(r'\b(?:round|floor|trunc)\(\s*\w+\s*/\s*0?\.[1-7]\d*\s*\)',line):
                bad.append(f"{file.name}:{i} possible sprite decimation. Keep the source grid and scale the camera.")
            if re.search(r"drawTree\(.*?,\s*0?\.[1-3]\d*\s*\)",line):
                print(f"{file.name}:{i} very small tree. Verify trunk and canopy in the foreground.",file=sys.stderr)
    need(not bad,"\n".join(bad))
    if engine!="studio":
        inspect(plan)
        need(not release, "Custom / compact renderer. Use the visual acceptance checklist and equivalent native-scale proof.")
        print("Custom / compact. Only geography and the common sampling mistake were checked.")
        return
    build(path,plan,verify=True)
    checks=plan.get("checks",[])
    ids={p["id"] for p in plan["places"]}
    need(isinstance(checks,list) and checks,"Add plan.checks for live, unobstructed close views")
    kinds={"person","car","bus","rider","door","water","ferry","passenger","seated","motion"}
    for q in checks:
        need(isinstance(q,dict) and text(q.get("place")) and q["place"] in ids,"Check needs a place ID")
        need(q.get("camera") in (None,"ferry"),"Unknown check camera")
        need(number(q.get("time")) and q["time"]>=0 and number(q.get("zoom")) and .76<=q["zoom"]<=4.4,"Check time or zoom out of range")
        ex=q.get("expect")
        need(isinstance(ex,list) and ex and all(text(k) and k in kinds for k in ex),"Invalid check expectations")
    for p in plan["places"]:
        if "witness" in p:
            need(vec(p["witness"],3) and p["witness"][2]>0,"Set witness=[a,b,height] on the visible landmark surface")
    actions=plan.get("actionChecks",[])
    need(isinstance(actions,list),"actionChecks must be a list")
    for q in actions:
        need(isinstance(q,dict) and text(q.get("place")) and q["place"] in ids,"Action needs a place ID")
        need(text(q.get("watch")) and vec(q.get("at"),3),"Describe the interaction in watch and set at=[a,b,z] at contact")
        times=q.get("times")
        need(isinstance(times,list) and 3<=len(times)<=5 and all(number(t) and t>=0 for t in times)
             and all(a<b for a,b in zip(times,times[1:])),"Use 3 to 5 increasing action times in seconds")
        need(type(q.get("radius",64)) is int and 12<=q.get("radius",64)<=160,"Action radius must be 12 to 160 pixels")
        need(number(q.get("zoom",1.6)) and .76<=q.get("zoom",1.6)<=4.4,"Action zoom out of range")
    if release:
        scene=read(path/"scene.js")
        need(not plan.get("study"), "Calibration only. Replace study geometry, plan and checks, then remove study.")
        def structure(s):
            s=re.sub(r"//[^\n]*|/\*[\s\S]*?\*/","",s)
            return re.sub(r"\s+","",re.sub(r"""'[^'\n]*'|"[^"\n]*"|\b\w+\b""","_",s))
        base=structure(read(STUDIO/"scene.js"))
        body=structure(scene)
        need(body!=base and base not in body,"The calibration scene is still present. Build the local geometry.")
        need("function market(a,b)" not in scene or "function plaza(a,b)" not in scene or "Harbor shuttle" not in json.dumps(plan),
             "Unchanged calibration landmarks and service detected")
        need(all(text(p.get("signature")) for p in plan["places"]), "Record signature for each stop, a visible shape or action to check without UI labels.")
        need(any(q["zoom"]>=1.5 for q in checks),"Add a close check (zoom >= 1.5)")
        if plan.get("population",True):
            need(any("person" in q["expect"] for q in checks),"Add a full-size person check for a populated street.")
        if plan.get("traffic",True):
            need(any(set(q["expect"]) & {"car","bus"} for q in checks),"Add a vehicle check for a motor street.")
    if report:
        result=json.loads(read(report))
        need(result.get("sha256")==hashlib.sha256((path/"index.html").read_bytes()).hexdigest(),
             "Captures are stale. Capture the rebuilt page.")
        need(result.get("errors")==[] and len(result.get("details",[]))==len(checks)
             and len(result.get("files",[]))==len(ids)*6,"Incomplete or failed capture. Inspect report.")
        if release:
            need(not result.get("focus"),"A focused pass cannot certify delivery")
            for q in result["details"]:
                for suffix in ("-a.png","-b.png"):
                    need((Path(report).parent/(q["key"]+suffix)).is_file(),"Missing detail image")
            need([v.get("check") for v in result["details"]]==checks,"Capture actual plan checks again")
            need({(v.get("id"),v.get("mood"),v.get("file","").split("-")[0]) for v in result["files"]}==
                 {(i,m,w) for i in ids for m in (0,1,2) for w in ("390","1280")},"Missing phone, desktop or lighting coverage")
            evidence=result.get("subjects") or {}
            need(evidence and evidence.get("problems")==[],"Run the current capture script to verify subjects")
            need([(v.get("id"),v.get("witness")) for v in evidence.get("landmarks",[]) if v.get("matches",0)>=4]==
                 [(p["id"],p["witness"]) for p in plan["places"] if "witness" in p],"Missing landmark evidence")
            traffic={v.get("kind") for v in evidence.get("traffic",[]) if v.get("distance",0)>=1}
            need(all((set(q["expect"]) & {"car","bus"}) <= traffic for q in checks),
                 "Missing tracked vehicle motion. Legacy renderer? Verify IDs and motion manually and report this limitation.")
            for v in result["files"]+result["entries"]+result["streets"]+result["actions"]:
                need((Path(report).parent/v["file"]).is_file(),"Missing screenshot "+v["file"])
            need(len(result["entries"])==2 and result["streets"],"Capture both entry views and adjacent streets")
        if actions:
            recorded=result.get("actions",[])
            need(isinstance(recorded,list) and len(recorded)==len(actions) and all(
                 isinstance(x,dict) and x.get("check")==q and x.get("drift")==0 and
                 vec(x.get("changes"),len(q["times"])-1) and min(x["changes"])>0
                 for x,q in zip(recorded,actions)),"Incomplete action evidence. Inspect the action strips and run capture again.")
        print("Browser evidence matches this build. Visual review still required.")
    else:
        print("PREFLIGHT ONLY. Capture this build and review with --report before delivery.")
    print(f"{len(ids)} stops, {len(checks)} close checks. Verify landmarks against references by eye.")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action",choices=["new","build","check","project","review","proof"])
    parser.add_argument("path",type=Path,help="Project directory, or JSON file for check/project")
    parser.add_argument("--out",type=Path,help="New proof directory for screenshots and evidence")
    parser.add_argument("--focus",help="Quick local proof of a single stop ID, never a release")
    parser.add_argument("--span",type=float,default=1100,help="Approximate full ground span for project")
    parser.add_argument("--plan",action="store_true",help="Print a copy of the whole plan with suggested a,b coordinates")
    parser.add_argument("--waterfront",action="store_true",help="Open on the pier (compact: canal study)")
    parser.add_argument("--compact",action="store_true",help="Explicitly use the legacy lightweight studies")
    parser.add_argument("--release",action="store_true",help="Reject demo content and incomplete local checks")
    parser.add_argument("--report",type=Path,help="Verify capture.cjs results against this build")
    parser.add_argument("--offline", action="store_true", help="new only: use embedded art and skip NB3 provisioning")
    args=parser.parse_args()
    if (args.out or args.focus) and args.action!="proof":
        parser.error("--out and --focus require proof")
    if args.action=="proof" and not args.out:
        parser.error("Choose a fresh proof directory with --out")
    if args.offline and args.action!="new":
        parser.error("--offline is for new only")
    if (args.release or args.report) and args.action!="review":
        parser.error("--release / --report are for review only")
    if args.compact and args.action!="new":
        parser.error("--compact is for new only")
    if args.waterfront and args.action!="new":
        parser.error("--waterfront is for new only")
    if args.plan and args.action!="project":
        parser.error("--plan is for project only")
    path=args.path
    if args.action=="new":
        need(not path.exists() or path.is_dir() and not any(p.name!=".git" for p in path.iterdir()),
             "Choose a new or empty directory. Existing project left intact")
        if not args.offline:
            tool=Path(__file__).resolve().with_name("nb3.py")
            result=subprocess.run([sys.executable,"-B",str(tool),"ensure"])
            need(result.returncode==0, "NB3 unavailable. Resolve installation first, or use new --offline for embedded art only.")
        shutil.copytree(TEMPLATE if args.compact else STUDIO,path,dirs_exist_ok=True)
        if args.waterfront and args.compact:
            for name in ("plan.json", "scene.js"):
                shutil.copyfile(TEMPLATE.parent/"waterfront"/name,path/name)
        elif args.waterfront:
            p=json.loads(read(path/"plan.json"))
            p["start"]="landing"
            (path/"plan.json").write_text(json.dumps(p,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    source=path/"plan.json" if path.is_dir() else path
    plan=json.loads(read(source))
    if args.action=="proof":
        need(plan.get("engine")=="studio","Use equivalent visual proof in the host renderer")
        need(not args.out.exists(),"Use a new output directory to preserve comparison frames")
        build(path,plan)
        if not args.focus:
            review(path,plan,True,None)
        command=["node",str(Path(__file__).with_name("capture.cjs")),str(path),str(args.out)]
        if args.focus:
            command+=["1.86",args.focus]
        need(subprocess.run(command).returncode==0,"Inspect capture issues and retry the failing view")
        if args.focus:
            print("LOCAL SAMPLE ONLY. Recheck all stops after the last change.")
        else:
            review(path,plan,True,args.out/"report.json")
    elif args.action=="project":
        suggest(plan,args.span,args.plan)
    elif args.action=="review":
        review(path,plan,args.release,args.report)
    elif args.action=="check":
        inspect(plan)
    else:
        build(path,plan)

if __name__=="__main__":
    try:
        main()
    except (ValueError,TypeError,OSError,OverflowError) as e:
        sys.exit("atlas: "+str(e))
