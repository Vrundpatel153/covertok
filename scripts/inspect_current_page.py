import websocket, json, time, os, base64

port_file = r'C:\Users\vrund\AppData\Local\Google\Chrome\User Data\DevToolsActivePort'
with open(port_file) as f:
    lines = [l.strip() for l in f.readlines() if l.strip()]

port = lines[0]
browser_path = lines[1]
ws_url = f"ws://127.0.0.1:{port}{browser_path}"

ws = websocket.create_connection(ws_url, timeout=30)
cmd_id = 1

def send(method, params=None):
    global cmd_id
    cid = cmd_id
    cmd_id += 1
    payload = {"id": cid, "method": method}
    if params:
        payload["params"] = params
    ws.send(json.dumps(payload))
    while True:
        raw = ws.recv()
        data = json.loads(raw)
        if data.get("id") == cid:
            return data

targets = send("Target.getTargets")
chat_target = [t for t in targets.get("result", {}).get("targetInfos", []) if "chatgpt" in t.get("url", "").lower()][0]

attach_res = send("Target.attachToTarget", {
    "targetId": chat_target["targetId"],
    "flatten": True
})
session_id = attach_res.get("result", {}).get("sessionId")

def send_page(method, params=None):
    global cmd_id
    cid = cmd_id
    cmd_id += 1
    payload = {"id": cid, "sessionId": session_id, "method": method}
    if params:
        payload["params"] = params
    ws.send(json.dumps(payload))
    while True:
        raw = ws.recv()
        data = json.loads(raw)
        if data.get("id") == cid:
            return data

# Capture page text
text_res = send_page("Runtime.evaluate", {
    "expression": """
    (function() {
        return {
            url: window.location.href,
            title: document.title,
            bodyText: document.body.innerText.slice(-2000),
            hasSendBtn: !!document.querySelector('button[data-testid="send-button"], button[aria-label="Send prompt"]'),
            sendDisabled: document.querySelector('button[data-testid="send-button"], button[aria-label="Send prompt"]')?.disabled,
            textareaVal: document.querySelector('#prompt-textarea')?.value || document.querySelector('.ProseMirror')?.innerText,
            errorAlerts: Array.from(document.querySelectorAll('[role="alert"], [data-testid*="error"]')).map(e => e.innerText)
        };
    })()
    """,
    "returnByValue": True
})
print("Page inspection:", json.dumps(text_res.get("result", {}).get("result", {}).get("value"), indent=2))

# Take screenshot
snap = send_page("Page.captureScreenshot")
if "result" in snap:
    with open("scripts/chatgpt_current_state.png", "wb") as f:
        f.write(base64.b64decode(snap["result"]["data"]))
    print("Saved screenshot to scripts/chatgpt_current_state.png")

ws.close()
