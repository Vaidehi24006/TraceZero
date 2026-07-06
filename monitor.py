"""
====================================================
DLP Main Monitor
====================================================
Central controller for the Context-Aware DLP System.
"""

import time

from capture_engine import capture_clipboard
from application_context import get_application_context
from communication_detector import get_communication_context
from detector import detect_sensitive_data
from decision_engine import make_decision
from logger import log_event
from config import TRUSTED_APPS
from ocr_engine import extract_text
from enforcement import enforce


def start_monitor():

    print("=" * 50)
    print("      CONTEXT-AWARE DLP MONITOR STARTED")
    print("=" * 50)

    last_content = ""

    trusted_apps = {

        app.lower()

        for app in TRUSTED_APPS

    }

    while True:

        try:

            # ==========================================
            # Capture Clipboard
            # ==========================================

            captured = capture_clipboard()

            if not captured:

                time.sleep(1)

                continue

            # ==========================================
            # Clipboard Text
            # ==========================================

            if captured["type"] == "text":

                current_content = captured["content"]

            # ==========================================
            # Clipboard Image
            # ==========================================

            elif captured["type"] == "image":

                print("\n🖼 Image detected in clipboard...")

                current_content = extract_text(

                    captured["content"]

                )

                if not current_content.strip():

                    print("No text detected from OCR.")

                    time.sleep(1)

                    continue

            else:

                time.sleep(1)

                continue

            # ==========================================
            # Duplicate Clipboard Check
            # ==========================================

            if current_content == last_content:

                time.sleep(1)

                continue

            print("\nClipboard Updated")
            print("-" * 50)

            # ==========================================
            # Application Context
            # ==========================================

            application_context = get_application_context()

            process_name = application_context.get(

                "process_name",

                ""

            ).lower()

            # ==========================================
            # Trusted Applications
            # ==========================================

            if process_name in trusted_apps:

                print(f"\nTrusted Application : {process_name}")

                result = {}

                result.update(application_context)

                result.update({

                    "decision": "ALLOW",

                    "risk_level": "Trusted",

                    "decision_score": 0,

                    "reason": "Trusted development application."

                })

                log_event(result)

                last_content = current_content

                time.sleep(1)

                continue

            # ==========================================
            # Communication Context
            # ==========================================

            communication_context = get_communication_context(

                application_context["pid"]

            )

            # ==========================================
            # Detection Engine
            # ==========================================

            analysis = detect_sensitive_data(

                current_content

            )

            # ==========================================
            # Decision Engine
            # ==========================================

            decision = make_decision(

                analysis,

                application_context,

                communication_context

            )

            # ==========================================
            # Merge Results
            # ==========================================

            result = {}

            result.update(application_context)

            result.update(analysis)

            result.update(decision)

            result["communication"] = communication_context

            # ==========================================
            # Logger
            # ==========================================

            log_event(result)

            # ==========================================
            # Enforcement
            # ==========================================

            enforce(

                decision["decision"],

                current_content

            )

            # ==========================================
            # Display Results
            # ==========================================

            print("\n========== DLP RESULT ==========\n")

            for key, value in result.items():

                print(f"{key} : {value}")

            last_content = current_content

            time.sleep(1)

        except KeyboardInterrupt:

            print("\nStopping DLP Monitor...")

            break

        except Exception as e:

            print(f"\nUnexpected Error : {e}")

            time.sleep(2)


if __name__ == "__main__":

    start_monitor()