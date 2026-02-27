import os
import subprocess
import platform

def list_files(path="."):
    try:
        return "\n".join(os.listdir(path))
    except Exception as e:
        return str(e)

def read_file(file_path):
    try:
        with open(file_path, "r") as f:
            return f.read()
    except Exception as e:
        return str(e)

def open_file(file_path):
    try:
        if platform.system() == "Darwin":
            subprocess.call(["open", file_path])
        elif platform.system() == "Windows":
            os.startfile(file_path)
        return f"Opened file: {file_path}"
    except Exception as e:
        return str(e)