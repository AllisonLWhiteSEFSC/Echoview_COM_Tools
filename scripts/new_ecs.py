# Create a template .ecs file via Echoview
# Prerequisites:
# 1) Must be operating on a Windows machine
# 2) Echoview must be installed with an active license
# 3) Current directory must contain at least one .raw file with the same transducer arrangements as the data to be calibrated (preferably a .raw file recorded during the calibration itself)

# Install any missing required packages
import importlib.util
import subprocess
import sys

def ensure_packages(packages):
    """Checks if packages are installed; installs missing ones via pip."""
    for import_name, pip_name in packages.items():
        if importlib.util.find_spec(import_name) is None:
            print(f"'{pip_name}' not found. Installing...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", pip_name])

# Map {"name_used_in_import": "name_used_in_pip"}
REQUIRED_PACKAGES = {
    "pywinauto": "pywinauto",
    "pyperclip": "pyperclip",
    "win32com": "pywin32",
}

ensure_packages(REQUIRED_PACKAGES)

# Register pywin32 DLL paths in the current session if it was just installed
try:
    import pywin32_bootstrap
except ImportError:
    pass

import win32com.client
import os
import time
import pyperclip
import win32con
import win32gui
import win32process
from pywinauto import Application, Desktop

# Open EV connection
EvApp = win32com.client.Dispatch("EchoviewCom.EvApplication")

# Create a new EV file
EvFile = EvApp.NewFile()

# Add all .raw files in current directory
from glob import glob
raw_files = sorted(glob(os.path.join(os.getcwd(), '*.raw')))
if not raw_files:
    raise FileNotFoundError(f"No .raw files found in {os.getcwd()}")

for file_path in raw_files:
    EvFile.Filesets.Item(0).Datafiles.Add(file_path)

# Use pywinauto to click "New" and "Save" to create a .ECS file template from Echoview according to the .raw data
# Find the live visible Echoview main window via win32gui
def find_echoview_hwnd(timeout=15):
    deadline = time.time() + timeout
    while time.time() < deadline:
        matches = []

        def enum_cb(hwnd, _):
            if not win32gui.IsWindowVisible(hwnd):
                return
            title = win32gui.GetWindowText(hwnd)
            if not title:
                return
            t_low = title.lower()
            if "- echoview" in t_low and not any(
                b in t_low for b in ("chrome", "edge", "firefox", "jupyter")
            ):
                matches.append((hwnd, title))

        win32gui.EnumWindows(enum_cb, None)
        if matches:
            print(f"Found Echoview window: '{matches[0][1]}'")
            return matches[0][0]
        time.sleep(0.5)

    raise TimeoutError("Timed out waiting for Echoview main window.")


ev_hwnd = find_echoview_hwnd(timeout=15)

# Bring to foreground via win32gui first, then attach pywinauto to that exact handle
win32gui.ShowWindow(ev_hwnd, win32con.SW_MAXIMIZE)
try:
    win32gui.SetForegroundWindow(ev_hwnd)
except Exception:
    pass
time.sleep(0.5)

app = Application(backend="win32").connect(handle=ev_hwnd)
ev_win = app.window(handle=ev_hwnd)
ev_win.set_focus()
time.sleep(0.3)

# Find visible "New" buttons in the Fileset window
new_btns = [b for b in ev_win.descendants(title="New") if b.is_visible()]
if not new_btns:
    ev_win.type_keys("{F8}")
    time.sleep(0.8)
    new_btns = [b for b in ev_win.descendants(title="New") if b.is_visible()]

if not new_btns:
    raise RuntimeError(
        "Could not find a visible 'New' button in Echoview's Fileset window."
    )

# Trigger the Calibration "New" button (use .click() first, falling back to .click_input())
target_btn = new_btns[-1]
target_btn.click_input()

# Wait for the standard Windows file dialog (#32770) regardless of its exact title
save_dlg = Desktop(backend="win32").window(class_name="#32770", visible_only=True)
save_dlg.wait("ready", timeout=10)
print(f"Opened dialog: '{save_dlg.window_text()}'")

output_ecs = os.path.abspath('EV Calibration Template.ecs')
if os.path.exists(output_ecs):
    os.remove(output_ecs)

pyperclip.copy(output_ecs)
file_edit = save_dlg.child_window(class_name="Edit")
file_edit.set_focus()
file_edit.type_keys("^a^v{ENTER}", with_spaces=True)

# Wait up to 10 seconds for the .ecs file to finish writing before quitting Echoview
for _ in range(20):
    if os.path.exists(output_ecs) and os.path.getsize(output_ecs) > 0:
        break
    time.sleep(0.5)
else:
    raise TimeoutError(f"Echoview did not create '{output_ecs}'.")

#Close Echoview
EvFile.Close()
EvApp.Quit()
del EvFile
del EvApp
