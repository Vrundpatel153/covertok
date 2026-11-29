import urllib.request, json, websocket, base64, time

req = urllib.request.Request("http://127.0.0.1:9222/json/new?http://localhost:8080/product.html?handle=luxury-crossbody-wallet-phone-case", method="PUT")
with urllib.request.urlopen(req) as response:
    page_info = json.loads(response.read().decode())
    print("Opened new tab:", page_info.get("id"), page_info.get("url"))

ws = websocket.create_connection(page_info["webSocketDebuggerUrl"])

def send(method, params=None, cmd_id=1):
    ws.send(json.dumps({"id": cmd_id, "method": method, "params": params or {}}))
    while True:
        data = json.loads(ws.recv())
        if data.get("id") == cmd_id:
            return data

# Wait for page to render
time.sleep(2)

# Set desktop viewport
send("Emulation.setDeviceMetricsOverride", {
    "width": 1440,
    "height": 900,
    "deviceScaleFactor": 1,
    "mobile": False
}, cmd_id=10)

time.sleep(1)

# Capture screenshot of the product hero
snap = send("Page.captureScreenshot", {"format": "png"}, cmd_id=20)
if "result" in snap and "data" in snap["result"]:
    with open("scripts/pdp_verified_screen.png", "wb") as f:
        f.write(base64.b64decode(snap["result"]["data"]))
    print("Screenshot saved to scripts/pdp_verified_screen.png")

# Close the tab
close_req = urllib.request.Request(f"http://127.0.0.1:9222/json/close/{page_info['id']}", method="PUT")
try:
    urllib.request.urlopen(close_req)
except:
    pass
ws.close()
