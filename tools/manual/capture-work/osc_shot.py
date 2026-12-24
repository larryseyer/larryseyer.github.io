#!/usr/bin/env python3
"""Small OSC helper for manual screenshots. Does not modify the app repo."""
import os, sys, time, socket, shutil, subprocess

sys.path.insert(0, "/Users/larryseyer/AudioDevelopment/LarrySeyerDrums/scripts/osc")
import drums_osc

SHOT_DIR = "/tmp/lsd-manual-shots"
COPY_DIR = "/Users/larryseyer/larryseyer.github.io/tools/manual/capture-work"
HOST = os.environ.get("SEYER_OSC_HOST", "127.0.0.1")
PORT = int(os.environ.get("SEYER_OSC_PORT", "9100"))
REPLY = PORT + 1

os.makedirs(SHOT_DIR, exist_ok=True)
os.makedirs(COPY_DIR, exist_ok=True)

def _listen(timeout=2.0):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(("127.0.0.1", REPLY))
    s.settimeout(timeout)
    return s

def call(address, args=None, timeout=2.0, want=None):
    if args is None:
        args = []
    want = want or address
    listener = _listen(timeout)
    sender = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sender.sendto(drums_osc.encode(address, args), (HOST, PORT))
    deadline = time.time() + timeout
    matches = []
    others = []
    while time.time() < deadline:
        listener.settimeout(max(0.05, deadline - time.time()))
        try:
            data, _ = listener.recvfrom(65535)
        except socket.timeout:
            break
        addr, rargs = drums_osc.decode(data)
        if addr == want or addr.startswith(want + "/"):
            matches.append((addr, rargs))
            if addr == want or (want.endswith("/done") is False and addr in (want, want + "/done", want + "/error")):
                if address == "/drums/screenshot" and addr in ("/drums/screenshot/done", "/drums/screenshot/error"):
                    listener.close(); sender.close()
                    return addr, rargs
                if addr == want and address != "/drums/screenshot":
                    listener.close(); sender.close()
                    return addr, rargs
        else:
            others.append((addr, rargs))
    listener.close(); sender.close()
    if matches:
        return matches[0]
    return None, None

def q(address, args=None, timeout=1.5):
    addr, rargs = call(address, args or [], timeout=timeout, want=address)
    print(f"<< {addr} {rargs}")
    return rargs

def post(address, *args):
    sender = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sender.sendto(drums_osc.encode(address, list(args)), (HOST, PORT))
    sender.close()
    time.sleep(0.15)

def shot(name, settle=0.45):
    time.sleep(settle)
    addr, rargs = call("/drums/screenshot", [name], timeout=3.0, want="/drums/screenshot")
    print(f"SHOT {name}: {addr} {rargs}")
    src = os.path.join(SHOT_DIR, name + ".png")
    # path may be in rargs
    if rargs and isinstance(rargs[0], str) and rargs[0].endswith(".png"):
        src = rargs[0]
    dest = os.path.join(COPY_DIR, name + ".png")
    if os.path.exists(src):
        shutil.copy2(src, dest)
        out = subprocess.check_output(["sips", "-g", "pixelWidth", "-g", "pixelHeight", dest], text=True)
        print(out.strip(), "bytes", os.path.getsize(dest))
    else:
        print("MISSING", src)
    return dest

if __name__ == "__main__":
    cmd = sys.argv[1]
    rest = sys.argv[2:]
    if cmd == "q":
        args = [drums_osc._parse_arg(t) for t in rest[1:]]
        q(rest[0], args)
    elif cmd == "post":
        args = [drums_osc._parse_arg(t) for t in rest[1:]]
        post(rest[0], *args)
        print("posted", rest[0], args)
    elif cmd == "shot":
        shot(rest[0], settle=float(rest[1]) if len(rest) > 1 else 0.45)
    else:
        sys.exit("usage: osc_shot.py q|post|shot ...")
