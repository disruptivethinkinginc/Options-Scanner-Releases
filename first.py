"""What a person sees on Windows after downloading the installer: the warning, the way past it, the installer. And what Microsoft's virus scanner says."""
import glob, os, platform, subprocess, sys, time
from PIL import ImageGrab
os.makedirs("pictures", exist_ok=True); T = time.time()
def say(*a): print(f"{time.time() - T:6.1f}", *a, flush=True)
def shot(n): time.sleep(1); ImageGrab.grab().save(f"pictures/first-{n}.png")
def sh(*a, s=600):
    try: r = subprocess.run(a, capture_output=True, text=True, timeout=s, errors="replace"); return r.returncode, (r.stdout + r.stderr).strip()
    except subprocess.TimeoutExpired: return -1, "TIMEOUT"
say(platform.platform(), platform.machine())
URL = "https://github.com/disruptivethinkinginc/Options-Scanner-Releases/releases/latest/download/Options-Scanner-Windows.exe"
F = os.path.join(os.path.expanduser("~"), "Downloads", "Options-Scanner-Windows.exe"); os.makedirs(os.path.dirname(F), exist_ok=True); say("download", sh("curl.exe", "-sfL", "-o", F, URL)[0], os.path.getsize(F))
with open(F + ":Zone.Identifier", "w") as f: f.write(f"[ZoneTransfer]\nZoneId=3\nHostUrl={URL}\n")
# ---- the virus scanner, with today's list
mp = (sorted(glob.glob(os.path.join(os.environ["ProgramData"], r"Microsoft\Windows Defender\Platform\*\MpCmdRun.exe"))) or [r"C:\Program Files\Windows Defender\MpCmdRun.exe"])[-1]
say("scanner:", sh("powershell", "-NoProfile", "-Command", "(Get-Service WinDefend).Status; Get-MpComputerStatus | Select-Object AMServiceEnabled,AntivirusEnabled,RealTimeProtectionEnabled,AntivirusSignatureVersion,AntivirusSignatureLastUpdated | Format-List")[1])
say("newest list:", sh(mp, "-SignatureUpdate")[1][-200:]); code, out = sh(mp, "-Scan", "-ScanType", "3", "-File", F, "-DisableRemediation"); say("scan of the installer:", code, out[-300:])
app = os.path.join(os.environ["LOCALAPPDATA"], "Programs", "Options Scanner")
if os.path.isdir(app): code, out = sh(mp, "-Scan", "-ScanType", "3", "-File", app, "-DisableRemediation"); say("scan of the installed app:", code, out[-300:])
# ---- the warning, switched on as on a new PC
for key, name, kind, value in ((r"HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer", "SmartScreenEnabled", "REG_SZ", "Warn"), (r"HKLM\SOFTWARE\Policies\Microsoft\Windows\System", "EnableSmartScreen", "REG_DWORD", "1"), (r"HKLM\SOFTWARE\Policies\Microsoft\Windows\System", "ShellSmartScreenLevel", "REG_SZ", "Warn")): say("set", name, sh("reg", "add", key, "/v", name, "/t", kind, "/d", value, "/f")[0])
import uiautomation as ui
ui.SetGlobalSearchTimeout(3); before = {w.NativeWindowHandle for w in ui.GetRootControl().GetChildren()}
subprocess.Popen(["explorer.exe", F]); seen = None
def new(): return [w for w in ui.GetRootControl().GetChildren() if w.NativeWindowHandle not in before and w.Name != "Program Manager"]
def names(w):
    out = []
    for c, d in ui.WalkControl(w, includeTop=True, maxDepth=14):
        if c.Name and (not out or out[-1][1] != c.Name): out.append((c.ControlTypeName.replace("Control", ""), c.Name))
    return out[:40]
for i in range(40):
    seen = new()
    if seen: break
    time.sleep(1)
time.sleep(3); shot("1"); say("windows:", [(w.Name, w.ClassName) for w in new()])
for w in new(): say("  reads:", names(w))
def press(words):
    for w in new():
        for c, d in ui.WalkControl(w, maxDepth=14):
            if c.Name.strip().lower().startswith(words.lower()) and c.ControlTypeName in ("HyperlinkControl", "ButtonControl", "TextControl"):
                kind = c.ControlTypeName
                try: c.GetPattern(ui.PatternId.InvokePattern).Invoke()
                except Exception: c.Click(simulateMove=False)
                return kind
say("More info:", press("More info")); time.sleep(2); shot("2"); [say("  reads:", names(w)) for w in new()]
say("Run anyway:", press("Run anyway")); time.sleep(6); shot("3"); say("windows:", [(w.Name, w.ClassName) for w in new()]); [say("  reads:", names(w)) for w in new()]
say("Cancel:", press("Cancel")); time.sleep(2); shot("4"); os._exit(0)
