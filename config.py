"""
====================================================
DLP Configuration File
====================================================
Stores trusted applications, monitored applications,
sensitive file extensions, and system settings.
"""

# ==========================================
# Trusted Applications
# ==========================================

TRUSTED_APPS = [
    "Code.exe",          # VS Code
    "pycharm64.exe",
    "idea64.exe",        # IntelliJ
    "jupyter-lab.exe",
    "jupyter-notebook.exe",
    "eclipse.exe",
    "studio64.exe",      # Android Studio
    "devenv.exe",        # Visual Studio
]

# ==========================================
# Applications That Require Inspection
# ==========================================

UNTRUSTED_APPS = [
    "chrome.exe",
    "msedge.exe",
    "firefox.exe",
    "opera.exe",

    "WhatsApp.exe",
    "Discord.exe",
    "Skype.exe",
    "Teams.exe",
    "Telegram.exe",
    "Slack.exe",

    "OUTLOOK.EXE"
]

# ==========================================
# Sensitive File Types
# ==========================================

MONITORED_EXTENSIONS = [
    ".txt",
    ".java",
    ".py",
    ".cpp",
    ".c",
    ".cs",
    ".js",
    ".ts",
    ".php",
    ".go",
    ".rb",
    ".swift",
    ".kt",
    ".sql",
    ".json",
    ".xml",
    ".yaml",
    ".yml",
    ".env",
    ".pem",
    ".key"
]

# ==========================================
# Risk Thresholds
# ==========================================

LOW_RISK = 30
MEDIUM_RISK = 60
HIGH_RISK = 80
CRITICAL_RISK = 100

print("✅ DLP Configuration Loaded Successfully!")