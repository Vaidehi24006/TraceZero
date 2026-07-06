"""
====================================================
Destination Detection Engine
====================================================
Maps network destinations to well-known cloud services.
This module is intentionally independent so that it can
later work with DNS, browser history, proxy logs, or
packet inspection.
"""

# ==========================================
# Known Cloud Destinations
# ==========================================

KNOWN_DESTINATIONS = {

    # OpenAI
    "chat.openai.com": "ChatGPT",

    # Anthropic
    "claude.ai": "Claude",

    # Google
    "gemini.google.com": "Gemini",
    "mail.google.com": "Gmail",
    "drive.google.com": "Google Drive",

    # Microsoft
    "teams.microsoft.com": "Microsoft Teams",
    "outlook.office.com": "Outlook",
    "onedrive.live.com": "OneDrive",

    # Collaboration
    "discord.com": "Discord",
    "discordapp.com": "Discord",
    "slack.com": "Slack",

    # Development
    "github.com": "GitHub",

    # Cloud Storage
    "dropbox.com": "Dropbox"
}


# ==========================================
# Destination Detection
# ==========================================

def detect_destination(hostname):
    """
    Returns the destination service name.

    Parameters
    ----------
    hostname : str

    Returns
    -------
    str
    """

    if not hostname:
        return "Unknown"

    hostname = hostname.lower()

    for domain, service in KNOWN_DESTINATIONS.items():

        if domain in hostname:

            return service

    return "Unknown"


print("✅ Destination Detection Module Ready!")


# ==========================================
# Testing
# ==========================================

if __name__ == "__main__":

    tests = [

        "chat.openai.com",
        "claude.ai",
        "gemini.google.com",
        "mail.google.com",
        "github.com",
        "discord.com",
        "dropbox.com",
        "randomwebsite.com"

    ]

    print("\n========== DESTINATION TEST ==========\n")

    for host in tests:

        print(f"{host}  -->  {detect_destination(host)}")