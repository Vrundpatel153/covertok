import requests
import json

DAEMON_URL = "http://127.0.0.1:9333"

# 1. Scroll to bottom
code = """() => {
    window.scrollTo(0, document.body.scrollHeight);
    const scrollBtn = document.querySelector('button[aria-label*="scroll"], button[data-testid*="scroll"]');
    if (scrollBtn) scrollBtn.click();
    return { scrollY: window.scrollY, height: document.body.scrollHeight };
}"""
resp = requests.post(f"{DAEMON_URL}/action", json={"action": "eval", "fn": code})
print("Scroll eval:", resp.json())

# 2. Take screenshot
snap = requests.post(f"{DAEMON_URL}/action", json={"action": "screenshot", "path": "scripts/bottom_snap.png"})
print("Snap:", snap.json())
