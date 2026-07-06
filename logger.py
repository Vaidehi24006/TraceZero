"""
==========================================
DLP Incident Logger
==========================================
Stores every DLP event into a log file.
"""

import os
from datetime import datetime


LOG_FOLDER = "logs"
LOG_FILE = os.path.join(LOG_FOLDER, "dlp_logs.txt")


# Create log folder if it doesn't exist
os.makedirs(LOG_FOLDER, exist_ok=True)


def log_event(result):

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(LOG_FILE, "a", encoding="utf-8") as file:

        file.write("=" * 60 + "\n")
        file.write(f"Timestamp : {timestamp}\n")

        for key, value in result.items():
            file.write(f"{key} : {value}\n")

        file.write("=" * 60 + "\n\n")


print("✅ Logger Ready!")