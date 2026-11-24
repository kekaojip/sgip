source /etc/network_turbo >/dev/null 2>&1; mkdir -p /root/.ssh && chmod 700 /root/.ssh
[ -f /root/.ssh/relay_key ] || ssh-keygen -q -t ed25519 -N "" -C autodl-relay -f /root/.ssh/relay_key
cat > /root/.ssh/gh_proxy.py <<'PYEOF'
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
PYEOF
printf 'Host github.com\n  HostName ssh.github.com\n  Port 443\n  User git\n  IdentityFile /root/.ssh/relay_key\n  IdentitiesOnly yes\n  StrictHostKeyChecking accept-new\n  ProxyCommand python3 /root/.ssh/gh_proxy.py %%h %%p\n' > /root/.ssh/relay_ssh_config
cp /root/.ssh/relay_key.pub /root/公钥.txt
echo; echo "====== 复制下面以 ssh-ed25519 开头的这一整行 ======"; cat /root/.ssh/relay_key.pub; echo "=================================================="
echo "加好 Deploy key 后不用管，这里每 15 秒自动试一次，连上会自己继续。"
n=0; until [ -d /root/sgip/.git ] || GIT_SSH_COMMAND="ssh -F /root/.ssh/relay_ssh_config" git clone -q git@github.com:kekaojip/sgip.git /root/sgip 2>/tmp/relay_clone_err; do n=$((n+1)); [ $((n%4)) = 0 ] && echo "还没连上（试了 $n 次）：$(tail -1 /tmp/relay_clone_err)"; sleep 15; done
cd /root/sgip && GIT_SSH_COMMAND="ssh -F /root/.ssh/relay_ssh_config" git pull -q; bash start.sh
