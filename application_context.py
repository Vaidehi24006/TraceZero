# ==========================================
# Phase 18 : Application Context Detection
# ==========================================

import win32gui
import win32process
import psutil


# ==========================================
# Get Active Application Context
# ==========================================

def get_application_context():
    """
    Returns information about the currently active application.
    """

    hwnd = win32gui.GetForegroundWindow()

    window_title = win32gui.GetWindowText(hwnd)

    _, pid = win32process.GetWindowThreadProcessId(hwnd)

    process = psutil.Process(pid)

    process_name = process.name()

    exe_path = process.exe()

    return {
        "process_name": process_name,
        "window_title": window_title,
        "pid": pid,
        "exe_path": exe_path
    }



# ==========================================
# Testing
# ==========================================

if __name__ == "__main__":

    context = get_application_context()

    print("\n========== APPLICATION CONTEXT ==========\n")

    for key, value in context.items():
        print(f"{key} : {value}")

    