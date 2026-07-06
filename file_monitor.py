"""
====================================================
File Monitor
====================================================
Monitors folders for newly created or modified files.
"""

from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time

from capture_engine import capture_file
from detector import detect_sensitive_data
from decision_engine import make_decision
from logger import log_event


# ==========================================
# File Event Handler
# ==========================================

class FileMonitorHandler(FileSystemEventHandler):

    def process_file(self, file_path):

        file_path = Path(file_path)

        if not file_path.exists():
            return

        print(f"\n📄 File Detected : {file_path.name}")

        content = capture_file(str(file_path))

        if not content:
            return

        analysis = detect_sensitive_data(content)

        decision = make_decision(
            analysis,
            application_context={
                "process_name": "File Monitor",
                "window_title": str(file_path),
                "pid": 0,
                "exe_path": ""
            },
            communication_context=None
        )

        result = {}

        result.update({

            "file_name": file_path.name,

            "file_path": str(file_path)

        })

        result.update(analysis)

        result.update(decision)

        log_event(result)

        print("\n========== FILE ANALYSIS ==========\n")

        for key, value in result.items():

            print(f"{key} : {value}")

    # --------------------------------------

    def on_created(self, event):

        if not event.is_directory:

            self.process_file(event.src_path)

    # --------------------------------------

    def on_modified(self, event):

        if not event.is_directory:

            self.process_file(event.src_path)


# ==========================================
# Start Monitoring
# ==========================================

def start_file_monitor(folder):

    folder = Path(folder)

    if not folder.exists():

        print("Folder does not exist.")

        return

    observer = Observer()

    observer.schedule(

        FileMonitorHandler(),

        str(folder),

        recursive=True

    )

    observer.start()

    print(f"\n✅ Monitoring Folder : {folder}")

    try:

        while True:

            time.sleep(1)

    except KeyboardInterrupt:

        observer.stop()

    observer.join()


# ==========================================
# Testing
# ==========================================

if __name__ == "__main__":

    folder = input("Enter Folder To Monitor : ")

    start_file_monitor(folder)