# safety.py

ALLOWED_APPS = [
    "Google Chrome",
    "Visual Studio Code",
    "Notes"
]

def is_app_allowed(app_name):
    return app_name in ALLOWED_APPS