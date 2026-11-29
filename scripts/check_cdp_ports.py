import urllib.request
import json

for port in [27610, 9222]:
    try:
        url = f"http://127.0.0.1:{port}/json/version"
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=3) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            print(f"Port {port} ACTIVE: {data}")
    except Exception as e:
        print(f"Port {port} inactive: {e}")
