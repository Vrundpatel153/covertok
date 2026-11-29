import websocket, json, time, os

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

# Attach to target AEDFADA3DFB3C3D1B8E073915CD694E7
attach_res = send("Target.attachToTarget", {
    "targetId": "AEDFADA3DFB3C3D1B8E073915CD694E7",
    "flatten": True
})
session_id = attach_res.get("result", {}).get("sessionId")
print(f"Attached with sessionId: {session_id}")

def send_to_page(method, params=None):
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

# Evaluate page state
eval_res = send_to_page("Runtime.evaluate", {
    "expression": """
    (function() {
        const textarea = document.querySelector('#prompt-textarea') || document.querySelector('.ProseMirror');
        const loginBtn = document.querySelector('button[data-testid="login-button"], a[href*="login"]');
        const fileInputs = Array.from(document.querySelectorAll('input[type="file"]')).map(i => ({
            id: i.id,
            accept: i.accept
        }));
        const buttons = Array.from(document.querySelectorAll('button')).map(b => b.getAttribute('aria-label') || b.innerText).filter(Boolean);
        return {
            title: document.title,
            url: window.location.href,
            hasTextarea: !!textarea,
            hasLoginBtn: !!loginBtn,
            fileInputs: fileInputs,
            buttonsCount: buttons.length
        };
    })()
    """,
    "returnByValue": True
})

print("Page State:", json.dumps(eval_res.get("result", {}).get("result", {}).get("value"), indent=2))
ws.close()
