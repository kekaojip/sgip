"""Start ComfyUI with one aiohttp tolerance: a custom node registering a GET route that already
exists makes aiohttp 3.14 abort the whole server. Skip such duplicates (and print them) instead."""
import os, runpy, sys
import aiohttp.web_urldispatcher as u

_orig = u.Resource.add_route


def add_route(self, method, handler, **kw):
    try:
        return _orig(self, method, handler, **kw)
    except RuntimeError as e:
        if "already registered" in str(e):
            print(f"[relay-patch] skipped duplicate route {method} {getattr(self, 'canonical', '?')}", flush=True)
            return None
        raise


u.Resource.add_route = add_route
os.chdir("/root/ComfyUI")
sys.path.insert(0, "/root/ComfyUI")
sys.argv = ["main.py"] + sys.argv[1:]
runpy.run_path("main.py", run_name="__main__")
