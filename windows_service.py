"""
====================================================
DLP Windows Service
====================================================
Runs the DLP Controller as a Windows Service.
"""

import win32serviceutil
import win32service
import win32event
import servicemanager
import threading

from controller import start_controller


class DLPService(win32serviceutil.ServiceFramework):

    _svc_name_ = "ContextAwareDLP"

    _svc_display_name_ = "Context Aware DLP Service"

    _svc_description_ = (
        "Clipboard and File Monitoring Data Leakage Prevention Service"
    )

    def __init__(self, args):

        win32serviceutil.ServiceFramework.__init__(self, args)

        self.stop_event = win32event.CreateEvent(
            None,
            0,
            0,
            None
        )

        self.running = True

    # -----------------------------------------

    def SvcStop(self):

        self.ReportServiceStatus(
            win32service.SERVICE_STOP_PENDING
        )

        self.running = False

        win32event.SetEvent(self.stop_event)

    # -----------------------------------------

    def SvcDoRun(self):

        servicemanager.LogInfoMsg(
            "Context Aware DLP Service Started."
        )

        worker = threading.Thread(
            target=start_controller,
            daemon=True
        )

        worker.start()

        win32event.WaitForSingleObject(
            self.stop_event,
            win32event.INFINITE
        )

        servicemanager.LogInfoMsg(
            "Context Aware DLP Service Stopped."
        )


if __name__ == "__main__":

    win32serviceutil.HandleCommandLine(
        DLPService
    )