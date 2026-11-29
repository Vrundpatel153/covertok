import subprocess
import time
import os
import urllib.request
import json
import psutil

CHROME_EXE = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

def get_chrome_pids():
    pids = []
    for p in psutil.process_iter(['pid', 'name']):
        if p.info['name'] and 'chrome' in p.info['name'].lower():
            pids.append(p.info['pid'])
    return pids

def main():
    pids = get_chrome_pids()
    print(f"Active Chrome processes: {len(pids)}")
    
    if pids:
        print("Sending graceful close to Chrome...")
        subprocess.run(["taskkill", "/im", "chrome.exe"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        time.sleep(3)
        
        # Check if any still lingering
        remaining = get_chrome_pids()
        if remaining:
            print(f"Force closing {len(remaining)} lingering processes...")
            subprocess.run(["taskkill", "/f", "/im", "chrome.exe"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            time.sleep(2)

    print("Launching Chrome on WinSta0\\Default with port 9222...")
    cmd = [
        CHROME_EXE,
        "--remote-debugging-port=9222",
        "--remote-allow-origins=*",
        "--restore-last-session",
        "--disable-session-crashed-bubble",
        "https://chatgpt.com/c/6b03a0cf-bbc4-83ee-a119-794fc2326d1b"
    ]
    
    # Launch detached so it stays running on desktop
    proc = subprocess.Popen(
        cmd,
        creationflags=subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
    )
    print(f"Chrome launched with PID: {proc.pid}")
    
    # Wait for port 9222 to become available
    for i in range(15):
        time.sleep(1)
        try:
            with urllib.request.urlopen("http://127.0.0.1:9222/json/version", timeout=1) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                print("\n[SUCCESS] Connected to Chrome 9222!")
                print("Browser:", data.get("Browser"))
                print("WebSocket URL:", data.get("webSocketDebuggerUrl"))
                break
        except Exception as e:
            print(f"Waiting for 9222... ({i+1}/15)")

    try:
        with urllib.request.urlopen("http://127.0.0.1:9222/json/list", timeout=2) as resp:
            pages = json.loads(resp.read().decode("utf-8"))
            print(f"\nOpen pages ({len(pages)}):")
            for p in pages:
                print(f" - {p.get('title')} | {p.get('url')}")
    except Exception as e:
        print("Error fetching pages:", e)

if __name__ == "__main__":
    main()
