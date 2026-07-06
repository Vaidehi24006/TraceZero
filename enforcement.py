"""
====================================================
DLP Enforcement Module
====================================================
Handles enforcement actions when sensitive
data leakage is detected.
"""

import ctypes
import pyperclip


def enforce(decision, snippet=""):

    """
    Execute enforcement action.

    Parameters
    ----------
    decision : str
        Decision returned by Decision Engine.

    snippet : str
        Sensitive text detected.
    """

    if decision != "BLOCK":
        return

    # ----------------------------------
    # Clear Clipboard
    # ----------------------------------

    try:

        pyperclip.copy("")

    except Exception:
        pass

    # ----------------------------------
    # Windows Alert
    # ----------------------------------

    message = (
        "Sensitive information detected.\n\n"
        "Clipboard has been cleared.\n\n"
        "Potential data leakage prevented."
    )

    ctypes.windll.user32.MessageBoxW(

        0,

        message,

        "Context-Aware DLP",

        0x10

    )

    print("\n🚫 Enforcement Executed")