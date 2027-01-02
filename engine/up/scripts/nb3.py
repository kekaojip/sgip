#!/usr/bin/env python3
"""Find, provision, and run NB3's local creative tools for Pixel City Atlas."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

REPO = "cayden970207/nb3-pixel-craft"
REV = "532beffb69c577d1834813aa3d137dec07f5605c"
ROLES = {
    "character": ("tools/assemble_sheet.py", "tools/extract_nb3_strip.py",
                  "tools/build_quad_mannequins.py", "mannequins/MANNEQUIN_CATALOG.json"),
    "paperdoll": ("scripts/paper_doll.py", "scripts/fit.py", "kit/body/body.json", "kit/body/body.png"),
    "prop": ("scripts/prop_tool.py", "scripts/check_sprite.py", "scripts/starter_animal.py"),
    "scene": ("scripts/new_project.py", "scripts/check_scene.py", "kit/library/library.json"),
}
# Deliberately local workflows only. Paid image providers have their own opt-in.
TOOLS = {Path(p).stem: (role, p) for role, paths in ROLES.items()
         for p in paths if p.endswith(".py")}
TOOLS.update({"build_action_mannequins": ("character", "tools/build_action_mannequins.py"),
              "figure": ("paperdoll", "kit/figure.py"),
              "preflight": ("prop", "scripts/preflight.py"),
              "pet_sheet": ("prop", "scripts/pet_sheet.py"),
              "pet_walk": ("prop", "scripts/pet_walk.py"),
              "check_pet_sheet": ("prop", "scripts/check_pet_sheet.py")})

def config_root(variable, fallback):
    return Path(os.environ.get(variable) or fallback).expanduser()

USER = Path.home()
SHARED = USER/".agents"/"skills"
CODEX = config_root("CODEX_HOME", USER/".codex")/"skills"
USER_ROOTS = (
    SHARED,
    config_root("CLAUDE_CONFIG_DIR", USER/".claude")/"skills",
    USER/".gemini"/"skills",
    USER/".cursor"/"skills",
    config_root("XDG_CONFIG_HOME", USER/".config")/"opencode"/"skills",
    USER/".copilot"/"skills",
    CODEX,
)
SIBLINGS = Path(__file__).resolve().parents[2]

def install_root():
    """Keep downloads out of source checkouts and project-local skill folders."""
    if os.environ.get("PIXEL_CITY_SKILLS_DIR"):
        return Path(os.environ["PIXEL_CITY_SKILLS_DIR"]).expanduser()
    for root in USER_ROOTS:
        if root.resolve() == SIBLINGS:
            return root
    return SHARED

def name(role):
    return "nb3-pixel-"+role+"-craft"

def valid(path, role):
    if not all((path/p).is_file() for p in ("SKILL.md", *ROLES[role])):
        return False
    head=(path/"SKILL.md").read_text(encoding="utf-8").split("---",2)
    return len(head)==3 and any(line.strip().startswith("name:") and
        line.split(":",1)[1].strip().strip("'\"")==name(role) for line in head[1].splitlines())

def role_path(bundle, role):
    return bundle if role=="character" else bundle/"skills"/name(role)

def find(target, isolated=False):
    # Explicit destination isolates tests and separate installations from the host.
    roots=[target]
    if not isolated:
        if SIBLINGS.name == "skills":
            roots.append(SIBLINGS)
        roots.extend(USER_ROOTS)
    roots=list(dict.fromkeys(p.resolve() for p in roots))
    result={}
    for role in ROLES:
        paths=[]
        if not isolated and os.environ.get("NB3"):
            paths.append(role_path(Path(os.environ["NB3"]).expanduser(),role))
        # A separately installed role in the active tree beats a fallback bundle.
        for root in roots:
            paths.append(root/name(role))
            for bundle in (name("character"), "nb3-pixel-craft", "nb3-pixel-craft-"+REV[:10]):
                paths.append(role_path(root/bundle,role))
        for path in dict.fromkeys(paths):
            if valid(path, role):
                result[role]=path.resolve()
                break
    return result

def download(target):
    """Install one checked repository, staging it before publishing any entry."""
    target.mkdir(parents=True,exist_ok=True)
    choices=[target/name("character"),target/"nb3-pixel-craft",target/("nb3-pixel-craft-"+REV[:10])]
    dest=next((p for p in choices if not os.path.lexists(p)),None)
    if not dest:
        raise ValueError("Existing incomplete NB3 directories left intact. Point NB3 at a complete checkout.")
    helper=CODEX/".system/skill-installer/scripts/install-skill-from-github.py"
    with tempfile.TemporaryDirectory(prefix=".atlas-nb3-",dir=target) as tmp:
        stage=Path(tmp)/name("character")
        if target==CODEX.resolve() and helper.is_file():
            subprocess.run([sys.executable,"-B",str(helper),"--repo",REPO,"--ref",REV,
                "--path",".","--name",stage.name,"--dest",tmp,"--method","download"],
                check=True,stdout=subprocess.DEVNULL,timeout=180)
        else:
            if not shutil.which("git"):
                raise ValueError("Install Git, set NB3 to a local checkout, or use atlas.py new with --offline.")
            def git(*args):
                return subprocess.run(["git",*args],cwd=tmp,check=True,timeout=180,
                    stdout=subprocess.PIPE,text=True,env={**os.environ,"GIT_TERMINAL_PROMPT":"0"}).stdout.strip()
            git("init","-q",str(stage))
            git("-C",str(stage),"fetch","--depth=1","https://github.com/"+REPO+".git",REV)
            if git("-C",str(stage),"rev-parse","FETCH_HEAD")!=REV:
                raise ValueError("Unexpected NB3 revision")
            git("-C",str(stage),"checkout","--detach",REV)
            shutil.rmtree(stage/".git")
        for role in ROLES:
            src=role_path(stage,role)
            if not valid(src,role):
                raise ValueError("Incomplete NB3 download: "+role)
        if any(p.is_symlink() for p in stage.rglob("*")):
            raise ValueError("Unexpected symlink in downloaded NB3")
        if os.path.lexists(dest):
            raise ValueError("Installation changed during download. Run status again.")
        stage.rename(dest)
    # Discovery via nested paths works even when aliases are unsupported.
    for role in ROLES:
        alias=target/name(role)
        if os.path.lexists(alias):
            continue
        source=role_path(dest,role)
        try:
            alias.symlink_to(source.relative_to(target),target_is_directory=True)
        except OSError:
            print("Using nested skill at "+str(source),file=sys.stderr)
    return dest

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--skills-dir",type=Path,help="Use only this skills tree; ignore other installed copies")
    sub=ap.add_subparsers(dest="command",required=True)
    for command in ("status","ensure"):
        a=sub.add_parser(command,help="Inspect locally" if command=="status" else "Install the fixed NB3 bundle if missing")
        a.add_argument("roles",nargs="*",metavar="ROLE",help="scene prop character paperdoll (default: all)")
    where=sub.add_parser("where",help="Print one local skill directory; no download")
    where.add_argument("role",choices=ROLES)
    run=sub.add_parser("run",help="Invoke a local NB3 tool using this Python interpreter")
    run.add_argument("tool",choices=sorted(TOOLS))
    run.add_argument("args",nargs=argparse.REMAINDER)
    args=ap.parse_args()
    wanted=(getattr(args,"roles",[]) or list(ROLES))
    if args.command=="where": wanted=[args.role]
    if args.command=="run": wanted=[TOOLS[args.tool][0]]
    if set(wanted)-set(ROLES):
        ap.error("Choose among "+", ".join(ROLES))
    target=(args.skills_dir or install_root()).expanduser().resolve()
    def scan():
        return find(target,args.skills_dir is not None)
    found=scan()
    installed=None
    if args.command=="ensure" and set(wanted)-found.keys():
        installed=download(target)
        found=scan()
    missing=[k for k in wanted if k not in found]
    if args.command in ("status","ensure"):
        print(json.dumps({"target":str(target),"installed":str(installed) if installed else None,
              "skills":{k:str(found[k]/"SKILL.md") for k in wanted if k in found},
              "missing":missing},ensure_ascii=False,indent=2))
    if missing:
        raise ValueError("Missing "+", ".join(missing)+". Run nb3.py ensure first.")
    if args.command=="where":
        print(found[args.role])
    if args.command=="run":
        role,rel=TOOLS[args.tool]
        tool=found[role]/rel
        if not tool.is_file():
            raise ValueError(f"{args.tool} is not in this version. See {found[role]/'SKILL.md'}")
        if not set(args.args).intersection({"--help","-h"}):
            if args.tool=="build_action_mannequins" and not args.args:
                raise ValueError("Pass a local output directory to avoid writing to the installed skill.")
            if args.tool=="build_quad_mannequins" and not {"--out-dir","--preset"}.issubset(
                    {arg.split("=",1)[0] for arg in args.args}):
                raise ValueError("Choose --preset and a project-local --out-dir for the custom rig.")
        env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1")
        if role in ("prop","scene"):
            env["PVKIT"]=str(found[role]/"kit")
        return subprocess.run([sys.executable,"-B",str(tool),*args.args],env=env).returncode
    return 0

if __name__=="__main__":
    try:
        sys.exit(main())
    except (OSError,ValueError,subprocess.SubprocessError) as exc:
        sys.exit("NB3: "+str(exc))
