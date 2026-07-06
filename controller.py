"""
====================================================
DLP Controller
====================================================
Starts and manages all DLP monitoring modules.
"""

import threading

from monitor import start_monitor
from file_monitor import start_file_monitor


# ==========================================
# Configuration
# ==========================================

MONITORED_FOLDER = r"C:\Users\vaidehi Edaki\Desktop\TestFolder"


# ==========================================
# Main Controller
# ==========================================

def start_controller():

    print("\n========================================")
    print("      DLP CONTROLLER STARTED")
    print("========================================\n")

    clipboard_thread = threading.Thread(
        target=start_monitor,
        daemon=True
    )

    file_thread = threading.Thread(
        target=start_file_monitor,
        args=(MONITORED_FOLDER,),
        daemon=True
    )

    clipboard_thread.start()

    file_thread.start()

    clipboard_thread.join()

    file_thread.join()


# ==========================================
# Main
# ==========================================

if __name__ == "__main__":

    start_controller()