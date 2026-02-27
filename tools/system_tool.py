import subprocess
import platform

def open_application(app_name):

    if platform.system() == "Darwin":
        subprocess.call(["open", "-a", app_name])
    elif platform.system() == "Windows":
        subprocess.call(["start", app_name], shell=True)

    return f"Opened application: {app_name}"