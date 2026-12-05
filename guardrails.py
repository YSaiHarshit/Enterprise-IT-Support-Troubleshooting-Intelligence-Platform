import re

IT_Support_Keywords = [

    "computer", "laptop", "desktop", "workstation",
    "system", "device", "windows",

    "wifi", "wi-fi", "network", "internet",
    "vpn", "connection", "connectivity",

    "password", "login", "log in", "sign in",
    "account", "access", "authentication", "mfa",

    "email", "outlook", "mail", "teams",

    "printer", "printing", "software",
    "installation", "install", "application", "app",

    "keyboard", "mouse", "screen", "monitor",

    "technical", "troubleshoot", "troubleshooting",
    "error", "issue", "problem", "support",

    "server", "database", "browser",
    "microsoft", "office", "disk", "storage"

]

def it_support_query(query: str) -> bool:

    query = query.lower().strip()

    return any(
        re.search(r"\b" + re.escape(keyword) + r"\b", query)
        for keyword in IT_Support_Keywords
    )

def validate_query(query : str ):

    query = query.strip()

    if not query:

        return False,"Query cannot be empty."

    if len(query) > 1000:
        
        return False,"Query is too long."

    if not it_support_query(query):

        return False, (

            "I can only assist with "
            "enterprise IT support queries."
        )

    return True,None

