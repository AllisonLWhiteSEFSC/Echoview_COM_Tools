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
    "pyautogui": "pyautogui",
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

# Open EV connection
EvApp = win32com.client.Dispatch("EchoviewCom.EvApplication")

# Create a new EV file
EvFile = EvApp.NewFile()

# Add all .raw files in current directory
from glob import glob
raw_files = sorted(glob(os.path.join(os.getcwd(), '*.raw')))
print(raw_files)

for file_path in raw_files:
    EvFile.Filesets.Item(0).Datafiles.Add(file_path)

# Use PyAutoGUI to click "New" and "Save" to create a .ECS file template from Echoview according to the .raw data
import os
import time
import pyautogui
import win32con
import win32gui

# Find the main open Echoview window handle (matching "- Echoview" avoids hidden helper windows)
ev_hwnd = None

def find_ev(hwnd, _):
    global ev_hwnd
    if win32gui.IsWindowVisible(hwnd) and '- Echoview' in win32gui.GetWindowText(
        hwnd
    ):
        ev_hwnd = hwnd

win32gui.EnumWindows(find_ev, None)

if not ev_hwnd:
    raise RuntimeError('Could not find an open Echoview window.')

# Bypass Windows focus lock using Alt, restore if minimized, and bring to front
pyautogui.press('alt')
win32gui.ShowWindow(ev_hwnd, win32con.SW_RESTORE)
win32gui.SetForegroundWindow(ev_hwnd)
time.sleep(0.5)

# Read window coordinates and click the "New" button next to Calibration:
left, top, right, bottom = win32gui.GetWindowRect(ev_hwnd)
width = right - left
height = bottom - top

new_btn_x = left + int(width * 0.978)
new_btn_y = top + int(height * 0.465)
pyautogui.click(new_btn_x, new_btn_y)
time.sleep(1.2)

# Type the full .ecs save path into the Save As dialog and press Enter
output_ecs = os.path.abspath('EV Calibration Template.ecs')
if os.path.exists(output_ecs):
    os.remove(output_ecs) # Remove any existing template so Windows doesn't show an overwrite prompt
pyautogui.write(output_ecs, interval=0.01)
time.sleep(0.3)
pyautogui.press('enter')

#Close Echoview
EvFile.Close()
EvApp.Quit()
