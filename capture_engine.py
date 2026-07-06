"""
====================================================
Capture Engine
====================================================
Captures clipboard text, clipboard images,
and supported files.
"""

import os
import pyperclip

from screenshot_monitor import capture_screenshot


# ==========================================
# Clipboard Capture
# ==========================================

def capture_clipboard():
    """
    Captures clipboard content.

    Returns
    -------
    dict

    {
        "type": "text",
        "content": ...
    }

    or

    {
        "type": "image",
        "content": image_path
    }

    or

    None
    """

    # --------------------------------------
    # Try Clipboard Text
    # --------------------------------------

    try:

        text = pyperclip.paste()

        if isinstance(text, str) and text.strip():

            return {

                "type": "text",

                "content": text

            }

    except Exception:

        pass

    # --------------------------------------
    # Try Clipboard Image
    # --------------------------------------

    image_path = capture_screenshot()

    if image_path:

        return {

            "type": "image",

            "content": image_path

        }

    return None


# ==========================================
# File Capture
# ==========================================

def capture_file(file_path):

    if not os.path.exists(file_path):

        print("❌ File not found.")

        return None

    extension = os.path.splitext(file_path)[1].lower()

    supported_files = [

        ".txt",
        ".csv",
        ".json",
        ".xml",
        ".py",
        ".java",
        ".cpp",
        ".c",
        ".js",
        ".html",
        ".css"

    ]

    if extension not in supported_files:

        print("❌ Unsupported File Type.")

        return None

    try:

        with open(
            file_path,
            "r",
            encoding="utf-8",
            errors="ignore"
        ) as file:

            return file.read()

    except Exception as e:

        print(e)

        return None


print("✅ Capture Engine Ready!")


# ==========================================
# Testing
# ==========================================

if __name__ == "__main__":

    print("\n========== CAPTURE ENGINE ==========\n")

    result = capture_clipboard()

    if result:

        print(result["type"])

        print(result["content"])

    else:

        print("Nothing Captured.")