
import os
import sys
import time
import socket
import subprocess
import webbrowser
from pathlib import Path

# Project folder
if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys.executable).resolve().parent
else:
    BASE_DIR = Path(__file__).resolve().parent

PYTHON_EXE = (
    r"C:\Users\periy\AppData\Local\Programs"
    r"\Python\Python310\python.exe"
)

APP_FILE = BASE_DIR / "app.py"
PORT = 8501
URL = f"http://localhost:{PORT}"

def is_server_running():
    try:
        with socket.create_connection(("127.0.0.1", PORT), timeout=1):
            return True
    except OSError:
        return False

if not APP_FILE.exists():
    raise FileNotFoundError(f"app.py not found: {APP_FILE}")

if not is_server_running():
    log_path = BASE_DIR / "streamlit_launcher.log"

    with open(log_path, "a", encoding="utf-8") as log:
        subprocess.Popen(
            [
                PYTHON_EXE,
                "-m", "streamlit", "run",
                str(APP_FILE),
                "--server.headless=true",
                f"--server.port={PORT}"
            ],
            cwd=str(BASE_DIR),
            stdout=log,
            stderr=subprocess.STDOUT,
            creationflags=subprocess.CREATE_NO_WINDOW
        )

# Wait for Streamlit server
for _ in range(40):
    if is_server_running():
        break
    time.sleep(1)
else:
    raise RuntimeError("Streamlit could not start. Check the log file.")

# Open Chrome in app mode
chrome_paths = [
    Path(os.environ.get("PROGRAMFILES", "")) /
    "Google/Chrome/Application/chrome.exe",
    Path(os.environ.get("PROGRAMFILES(X86)", "")) /
    "Google/Chrome/Application/chrome.exe",
    Path(os.environ.get("LOCALAPPDATA", "")) /
    "Google/Chrome/Application/chrome.exe"
]

chrome = next((p for p in chrome_paths if p.exists()), None)

if chrome:
    subprocess.Popen(
        [str(chrome), f"--app={URL}"],
        creationflags=subprocess.CREATE_NO_WINDOW
    )
else:
    webbrowser.open(URL)
