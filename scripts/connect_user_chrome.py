import websocket, json, time, os

port_file = r'C:\Users\vrund\AppData\Local\Google\Chrome\User Data\DevToolsActivePort'
if not os.path.exists(port_file):
    print("DevToolsActivePort file does not exist.")
    exit(1)

with open(port_file) as f:
    lines = [l.strip() for l in f.readlines() if l.strip()]

port = lines[0]
browser_path = lines[1]
ws_url = f"ws://127.0.0.1:{port}{browser_path}"
print(f"Connecting to {ws_url} (timeout 60s)...")
print("Waiting for prompt / confirmation if Chrome requests Allow...")

try:
    ws = websocket.create_connection(ws_url, timeout=60)
    print("\n[SUCCESS] Connected to user's Chrome instance!")
    ws.send(json.dumps({"id": 1, "method": "Target.getTargets"}))
    res = json.loads(ws.recv())
    print(f"Found {len(res.get('result', {}).get('targetInfos', []))} targets:")
    for t in res.get("result", {}).get("targetInfos", []):
        if t.get("type") == "page":
            print(f"  - [{t.get('targetId')}] {t.get('title')} ({t.get('url')})")
    ws.close()
except Exception as e:
    print(f"\n[ERROR] Connection failed: {e}")
