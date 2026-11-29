import urllib.request, json, websocket, base64

with urllib.request.urlopen("http://127.0.0.1:9222/json/list") as response:
    pages = json.loads(response.read().decode())
    chatgpt_page = [p for p in pages if "chatgpt" in p.get("url", "").lower()][0]

ws = websocket.create_connection(chatgpt_page["webSocketDebuggerUrl"])

def send(method, params=None, cmd_id=1):
    ws.send(json.dumps({"id": cmd_id, "method": method, "params": params or {}}))
    while True:
        data = json.loads(ws.recv())
        if data.get("id") == cmd_id:
            return data

snap = send("Page.captureScreenshot", {"format": "png"}, cmd_id=10)
if "result" in snap and "data" in snap["result"]:
    with open("scripts/live_chatgpt_after_upload.png", "wb") as f:
        f.write(base64.b64decode(snap["result"]["data"]))
    print("Screenshot saved to scripts/live_chatgpt_after_upload.png")
ws.close()
