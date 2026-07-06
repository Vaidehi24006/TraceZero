import win32gui
import win32process
import psutil

# Get active window
hwnd = win32gui.GetForegroundWindow()

# Window title
title = win32gui.GetWindowText(hwnd)

# Process ID
_, pid = win32process.GetWindowThreadProcessId(hwnd)

# Process name
process = psutil.Process(pid)

print("=" * 40)
print("Active Window :", title)
print("Process Name  :", process.name())
print("Process ID    :", pid)
print("=" * 40)