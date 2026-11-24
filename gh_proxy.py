"""SSH ProxyCommand: reach GitHub through AutoDL's academic proxy if set, else directly."""
import os, select, socket, sys
host, port = sys.argv[1], int(sys.argv[2])
proxy = os.environ.get("https_proxy") or os.environ.get("http_proxy") or ""
sock = None
if proxy:
    try:
        hp = proxy.split("://")[-1].strip("/").split("@")[-1]
        ph, pp = hp.rsplit(":", 1)
        sock = socket.create_connection((ph, int(pp)), 20)
        sock.sendall(f"CONNECT {host}:{port} HTTP/1.1\r\nHost: {host}:{port}\r\n\r\n".encode())
        buf = b""
        while b"\r\n\r\n" not in buf:
            chunk = sock.recv(4096)
            if not chunk:
                raise OSError("proxy closed")
            buf += chunk
        if b" 200" not in buf.split(b"\r\n")[0]:
            raise OSError(buf.split(b"\r\n")[0].decode(errors="replace"))
    except Exception:
        sock = None
if sock is None:
    sock = socket.create_connection((host, port), 20)
sock.settimeout(None)
IN, OUT = sys.stdin.fileno(), sys.stdout.fileno()


def write_all(d):
    while d:
        d = d[os.write(OUT, d):]


stdin_open = True
while True:
    watch = [sock] + ([IN] if stdin_open else [])
    r, _, _ = select.select(watch, [], [])
    if sock in r:
        d = sock.recv(65536)
        if not d:
            break
        write_all(d)
    if stdin_open and IN in r:
        d = os.read(IN, 65536)
        if d:
            sock.sendall(d)
        else:
            stdin_open = False
            sock.shutdown(socket.SHUT_WR)
