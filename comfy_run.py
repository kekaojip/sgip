"""Submit an API-format ComfyUI workflow to the local ComfyUI and download its outputs.

usage: python3 comfy_run.py JOB.json OUT_DIR
       python3 comfy_run.py --probe
JOB.json is either the API-format prompt dict, or {"prompt": {...}}.
"""
import json, os, sys, time, uuid, urllib.request, urllib.parse

NO_PROXY = urllib.request.build_opener(urllib.request.ProxyHandler({}))
PORTS = [int(p) for p in os.environ.get("COMFY_PORTS", "6006,8188,6008").split(",")]
MAX_BYTES = 95 * 1024 * 1024  # GitHub rejects files over 100 MB


def get(url, timeout=10):
    with NO_PROXY.open(url, timeout=timeout) as r:
        return r.read()


def find_comfy():
    if os.environ.get("COMFY_URL"):
        return os.environ["COMFY_URL"].rstrip("/")
    for p in PORTS:
        base = f"http://127.0.0.1:{p}"
        try:
            json.loads(get(base + "/system_stats", 5))
            return base
        except Exception:
            continue
    return None


def main():
    if sys.argv[1:] == ["--probe"]:
        print(find_comfy() or "ComfyUI not found on ports %s" % PORTS)
        return 0
    job, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    data = json.load(open(job, encoding="utf-8"))
    prompt = data.get("prompt", data)
    if "nodes" in prompt and "links" in prompt:
        print("这是 ComfyUI 界面格式的工作流，需要 API 格式（Export (API)）。")
        return 3
    base = None
    for _ in range(60):  # ComfyUI may still be starting
        base = find_comfy()
        if base:
            break
        time.sleep(10)
    if not base:
        print("ComfyUI not reachable on", PORTS)
        return 4
    print("comfy:", base)
    body = json.dumps({"prompt": prompt, "client_id": str(uuid.uuid4())}).encode()
    req = urllib.request.Request(base + "/prompt", body, {"Content-Type": "application/json"})
    try:
        resp = json.loads(NO_PROXY.open(req, timeout=60).read())
    except urllib.error.HTTPError as e:
        print("submit failed:", e.code, e.read().decode(errors="replace")[:4000])
        return 5
    pid = resp["prompt_id"]
    print("prompt_id:", pid, "node_errors:", resp.get("node_errors"))
    t0 = time.time()
    while True:
        hist = json.loads(get(f"{base}/history/{pid}", 30))
        if pid in hist:
            break
        if int(time.time() - t0) % 60 < 5:
            print(f"waiting... {int(time.time() - t0)}s", flush=True)
        time.sleep(5)
    entry = hist[pid]
    status = entry.get("status", {})
    print("status:", json.dumps(status, ensure_ascii=False)[:3000])
    print("seconds:", int(time.time() - t0))
    saved = 0
    for node_id, outputs in entry.get("outputs", {}).items():
        for kind, items in outputs.items():
            if not isinstance(items, list):
                continue
            for it in items:
                if not isinstance(it, dict) or "filename" not in it:
                    continue
                q = urllib.parse.urlencode({k: it.get(k, "") for k in ("filename", "subfolder", "type")})
                blob = get(f"{base}/view?{q}", 300)
                name = f"{node_id}_{it['filename']}"
                if len(blob) > MAX_BYTES:
                    print("too big for GitHub, skipped:", name, len(blob))
                    continue
                with open(os.path.join(out, name), "wb") as f:
                    f.write(blob)
                saved += 1
                print("saved:", name, len(blob))
    print("files saved:", saved)
    return 0 if status.get("status_str", "success") == "success" else 6


if __name__ == "__main__":
    sys.exit(main())
