source /etc/network_turbo >/dev/null 2>&1; mkdir -p /root/.ssh && chmod 700 /root/.ssh
[ -f /root/.ssh/relay_key ] || ssh-keygen -q -t ed25519 -N "" -C autodl-relay -f /root/.ssh/relay_key
cat > /root/.ssh/gh_proxy.py <<'PYEOF'
"""SSH ProxyCommand for GitHub: try several routes, keep the first that answers with an SSH banner."""
import os, select, socket, sys, time
proxy = os.environ.get("https_proxy") or os.environ.get("http_proxy") or ""
LOG = "/tmp/gh_route.log"


def note(msg):
    try:
        with open(LOG, "a") as f:
            f.write(time.strftime("%H:%M:%S ") + msg + "\n")
    except OSError:
        pass


def via_proxy(host, port):
    hp = proxy.split("://")[-1].strip("/").split("@")[-1]
    ph, pp = hp.rsplit(":", 1)
    s = socket.create_connection((ph, int(pp)), 10)
    s.sendall(f"CONNECT {host}:{port} HTTP/1.1\r\nHost: {host}:{port}\r\n\r\n".encode())
    buf = b""
    while b"\r\n\r\n" not in buf:
        c = s.recv(4096)
        if not c:
            raise OSError("proxy closed")
        buf += c
    head, rest = buf.split(b"\r\n\r\n", 1)
    if b" 200" not in head.split(b"\r\n")[0]:
        raise OSError(head.split(b"\r\n")[0].decode(errors="replace"))
    return s, rest


def direct(host, port):
    return socket.create_connection((host, port), 10), b""


routes = []
if proxy:
    routes += [(via_proxy, "ssh.github.com", 443), (via_proxy, "github.com", 22)]
routes += [(direct, "ssh.github.com", 443), (direct, "github.com", 22)]
if os.environ.get("GH_ROUTES_TEST"):
    routes = [(direct, h, int(p)) for h, p in (x.split(":") for x in os.environ["GH_ROUTES_TEST"].split(","))]

sock, first = None, b""
for attempt in range(2):
    for fn, h, p in routes:
        try:
            s, got = fn(h, p)
            s.settimeout(8)
            while b"\n" not in got:
                c = s.recv(4096)
                if not c:
                    raise OSError("closed before SSH banner")
                got += c
            if not got.startswith(b"SSH-"):
                raise OSError("not an SSH server")
            sock, first = s, got
            note(f"ok {fn.__name__} {h}:{p}")
            break
        except Exception as e:
            note(f"fail {fn.__name__} {h}:{p}: {e}")
            try:
                s.close()
            except Exception:
                pass
    if sock:
        break
    time.sleep(3)
if sock is None:
    sys.exit("no route to GitHub SSH, see " + LOG)
sock.settimeout(None)
IN, OUT = sys.stdin.fileno(), sys.stdout.fileno()


def write_all(d):
    while d:
        d = d[os.write(OUT, d):]


write_all(first)
stdin_open = True
while True:
    r, _, _ = select.select([sock] + ([IN] if stdin_open else []), [], [])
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
PYEOF
printf 'Host github.com\n  HostName ssh.github.com\n  Port 443\n  User git\n  IdentityFile /root/.ssh/relay_key\n  IdentitiesOnly yes\n  StrictHostKeyChecking accept-new\n  ProxyCommand python3 /root/.ssh/gh_proxy.py %%h %%p\n' > /root/.ssh/relay_ssh_config
cp /root/.ssh/relay_key.pub /root/公钥.txt
echo; echo "====== 复制下面以 ssh-ed25519 开头的这一整行 ======"; cat /root/.ssh/relay_key.pub; echo "=================================================="
echo "加好 Deploy key 后不用管，这里每 15 秒自动试一次，连上会自己继续。"
n=0; until [ -d /root/sgip/.git ] || GIT_SSH_COMMAND="ssh -F /root/.ssh/relay_ssh_config" git clone -q git@github.com:kekaojip/sgip.git /root/sgip 2>/tmp/relay_clone_err; do n=$((n+1)); [ $((n%4)) = 0 ] && echo "还没连上（试了 $n 次）：$(tail -1 /tmp/relay_clone_err)"; sleep 15; done
cd /root/sgip && GIT_SSH_COMMAND="ssh -F /root/.ssh/relay_ssh_config" git pull -q; bash start.sh
