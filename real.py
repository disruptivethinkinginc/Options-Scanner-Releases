"""The real thing: version 2.0.9 is installed, finds the newest version on the public page by itself, and the button installs it."""
import glob, json, os, subprocess, sys, time, urllib.request
MAC, NAME, NEW, T, bad = sys.platform == "darwin", "Options Scanner", sys.argv[1], time.time(), []
os.makedirs("pictures", exist_ok=True)
DATA = os.path.join(os.path.expanduser("~/Library/Application Support") if MAC else os.environ["LOCALAPPDATA"], NAME)
def say(*a): print(f"{time.time() - T:6.1f}", *a, flush=True)
def ok(n, c, d=""):
    say("PASS" if c else "FAIL", n, "" if c else f"[{d}]")
    if not c: bad.append(n)
    return c
def shot(n):
    time.sleep(1.2)
    if MAC: subprocess.run(["screencapture", "-x", f"pictures/{n}.png"])
    else:
        from PIL import ImageGrab
        ImageGrab.grab().save(f"pictures/{n}.png")
def ask(path, method="GET", body=None):
    port = json.load(open(os.path.join(DATA, "app.lock")))["port"]
    r = urllib.request.Request(f"http://127.0.0.1:{port}{path}", method=method, data=None if body is None else json.dumps(body).encode(), headers={"X-Setup-Scanner": "1", "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r, timeout=30))
def until(what, s):
    end = time.time() + s
    while time.time() < end:
        try:
            got = what(ask("/api/update"))
            if got: return got
        except Exception: pass
        time.sleep(.2)
def is_(v): return lambda s: s if s["version"] == v and s["works"] else None
def gone(pid):
    for _ in range(100):
        if MAC: alive = subprocess.run(["kill", "-0", str(pid)], capture_output=True).returncode == 0
        else: alive = str(pid) in subprocess.run(["tasklist", "/FI", f"PID eq {pid}"], capture_output=True, text=True).stdout
        if not alive: return True
        time.sleep(.2)
def quit_():
    pid = json.load(open(os.path.join(DATA, "app.lock")))["pid"]
    if MAC: subprocess.run(["osascript", "-e", f'tell application "{NAME}" to quit'], capture_output=True, timeout=40)
    else: subprocess.run(["taskkill", "/PID", str(pid)], capture_output=True)              # as if someone closes the window
    return gone(pid)
# ---- install 2.0.9 as a person does
if MAC:
    APP = f"/Applications/{NAME}.app"; run = lambda *a: subprocess.run(a, check=True, capture_output=True)
    run("hdiutil", "attach", glob.glob("dist/*.dmg")[0], "-nobrowse", "-readonly", "-mountpoint", "/tmp/disk"); run("ditto", f"/tmp/disk/{NAME}.app", APP); run("hdiutil", "detach", "/tmp/disk", "-force")
    start = lambda: subprocess.run(["open", APP], check=True)
else:
    APP = os.path.join(os.environ["LOCALAPPDATA"], "Programs", NAME); subprocess.run([glob.glob("dist/*.exe")[0], "/VERYSILENT", "/SUPPRESSMSGBOXES", "/NORESTART"], check=True)
    start = lambda: subprocess.Popen([os.path.join(APP, NAME + ".exe")])
import platform
say(platform.platform(), platform.machine()); start(); s = until(is_("2.0.9"), 120); ok("version 2.0.9 is open", s, s); ask("/api/settings", "PUT", {"disclaimerAck": True, "horizon": 45}); ok("it closes", quit_())
# ---- a normal start: does it notice the new version without anyone pressing anything?
start(); t = time.time(); until(is_("2.0.9"), 90); s = until(lambda s: s if s["latest"] else None, 60); ok(f"it finds version {NEW} by itself", s and s["latest"]["version"] == NEW, s or ask("/api/update")); say(f"after {time.time() - t:.0f} s:", s and {k: v for k, v in s["latest"].items() if k != "notes"}, s and [n["version"] for n in s["latest"]["notes"]])
time.sleep(6); shot("1-it-says-so")
# ---- the button
t = time.time()
try: import uiautomation as ui
except Exception as e: ui = None; MAC or say("no UI Automation here:", repr(e)[:200])
if not ui: ask("/api/update/install", "POST")
else:
    ui.SetGlobalSearchTimeout(5); w = ui.WindowControl(searchDepth=1, Name=NAME); found = w.Exists(20)
    for words, name in (("and update", "2-what-is-new"), ("Update now", "3-pressed")):
        b = w.ButtonControl(searchDepth=40, SubName=words); there = found and b.Exists(20); ok(f"the window has the button {words!r}", there)
        if there: say("button:", b.Name); b.GetPattern(ui.PatternId.InvokePattern).Invoke(); t = time.time(); shot(name)
    try:
        now = ask("/api/update")
        if now["phase"] == "idle" and now["version"] != NEW: ok("the buttons start the update", False, now); ask("/api/update/install", "POST")
    except Exception: pass                                 # the app is closing already
s = until(is_(NEW), 240); ok(f"version {NEW} is open", s, "it did not come"); say(f"after {time.time() - t:.0f} s"); ok("it says that it was updated", s and s["after"] == {"ok": True, "from": "2.0.9", "to": NEW}, s); shot("4-after")
ok("the settings are still there", ask("/api/settings")["horizon"] == 45); ok("nothing newer is offered", ask("/api/update/check", "POST")["latest"] is None)
if MAC: r = subprocess.run(["codesign", "--verify", "--deep", "--strict", APP], capture_output=True, text=True); ok("its signature is whole", r.returncode == 0, r.stderr); say(subprocess.run(["defaults", "read", f"{APP}/Contents/Info", "CFBundleShortVersionString"], capture_output=True, text=True).stdout.strip())
ok("it closes", quit_()); start(); ok("and opens again", until(is_(NEW), 90)); shot("5-again"); quit_()
for f in ("swap.log", "setup.log"):
    f = os.path.join(DATA, "updates", f)
    if bad and os.path.exists(f): print("---", f, open(f, encoding="utf-8", errors="replace").read()[-2500:], flush=True)
print("ALL PASSED" if not bad else f"{len(bad)} FAILED: {bad}", flush=True); os._exit(len(bad) > 0)
