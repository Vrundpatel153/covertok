import subprocess
import time
import urllib.request
import json

CHROME_EXE = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
USER_DATA_DIR = r"C:\Users\vrund\AppData\Local\Google\Chrome\AutomationData"
TARGET_URL = "https://chatgpt.com/c/6b03a0cf-bbc4-83ee-a119-794fc2326d1b"

cmd = [
    CHROME_EXE,
    "--remote-debugging-port=9222",
    f"--user-data-dir={USER_DATA_DIR}",
    "--remote-allow-origins=*",
    "--restore-last-session",
    "--disable-session-crashed-bubble",
    TARGET_URL
]

print("Launching automation Chrome...")
proc = subprocess.Popen(cmd, creationflags=subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP)
print(f"Launched with PID: {proc.pid}")

for i in range(10):
    time.sleep(1)
    try:
        with urllib.request.urlopen("http://127.0.0.1:9222/json/version", timeout=1) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            print(f"[SUCCESS] Chrome 9222 ready! PID {proc.pid}")
            break
    except Exception as e:
        print(f"Waiting... ({i+1}/10)")
