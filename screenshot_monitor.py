"""
====================================================
Screenshot Monitor
====================================================
Captures images from the Windows clipboard.
"""

from PIL import ImageGrab
from pathlib import Path
import tempfile


def capture_screenshot():
    """
    Captures an image from the Windows clipboard.

    Returns
    -------
    str | None
        Path of the saved temporary image.
    """

    try:

        image = ImageGrab.grabclipboard()

        if image is None:
            return None

        temp_dir = Path(tempfile.gettempdir())

        image_path = temp_dir / "dlp_clipboard_image.png"

        image.save(image_path)

        return str(image_path)

    except Exception as e:

        print(f"Screenshot Capture Error: {e}")

        return None


print("✅ Screenshot Monitor Ready!")


# ==========================================
# Testing
# ==========================================

if __name__ == "__main__":

    print("\n========== SCREENSHOT MONITOR ==========\n")

    path = capture_screenshot()

    if path:

        print("✅ Screenshot Captured Successfully")

        print(f"Saved At : {path}")

    else:

        print("❌ No Image Found In Clipboard")