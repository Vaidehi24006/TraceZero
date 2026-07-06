"""
====================================================
OCR Engine
====================================================
Extracts text from screenshots or image files.
"""

from pathlib import Path
import easyocr

print("Loading OCR Engine...")

# ==========================================
# Initialize OCR Reader
# ==========================================

reader = easyocr.Reader(
    ['en'],
    gpu=False
)

print("✅ OCR Engine Loaded")


# ==========================================
# OCR Extraction
# ==========================================

def extract_text(image_path):
    """
    Extract text from an image.

    Parameters
    ----------
    image_path : str

    Returns
    -------
    str
    """

    image_path = Path(image_path)

    if not image_path.exists():

        print("❌ Image not found.")

        return ""

    try:

        results = reader.readtext(str(image_path))

        extracted_text = "\n".join(

            result[1]

            for result in results

        )

        return extracted_text

    except Exception as e:

        print(f"OCR Error: {e}")

        return ""


print("✅ OCR Extraction Ready!")


# ==========================================
# Testing
# ==========================================

if __name__ == "__main__":

    image = input("Enter Image Path: ")

    text = extract_text(image)

    print("\n========== OCR RESULT ==========\n")

    print(text if text else "No text detected.")