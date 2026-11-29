import websocket, json, time, os

port_file = r'C:\Users\vrund\AppData\Local\Google\Chrome\User Data\DevToolsActivePort'
lines = open(port_file).read().splitlines()
print(f"Connecting to ws://127.0.0.1:{lines[0]}{lines[1]} (timeout 60s)...")
ws = websocket.create_connection(f"ws://127.0.0.1:{lines[0]}{lines[1]}", timeout=60)

cmd_id = 1
def send(method, params=None, sid=None):
    global cmd_id
    cid = cmd_id
    cmd_id += 1
    p = {"id": cid, "method": method}
    if params: p["params"] = params
    if sid: p["sessionId"] = sid
    ws.send(json.dumps(p))
    while True:
        raw = ws.recv()
        d = json.loads(raw)
        if d.get("id") == cid:
            return d

targets = send("Target.getTargets")["result"]["targetInfos"]
chat_target = [t for t in targets if "chatgpt" in t.get("url", "").lower()][0]
sess = send("Target.attachToTarget", {"targetId": chat_target["targetId"], "flatten": True})["result"]["sessionId"]

inspect_js = """
(function() {
    // 1. Assistant message images
    const assistantImgs = Array.from(document.querySelectorAll('[data-message-author-role="assistant"] img, article img')).map(img => ({
        src: img.src ? img.src.substring(0, 100) : '',
        alt: img.alt,
        width: img.width,
        height: img.height,
        naturalWidth: img.naturalWidth,
        naturalHeight: img.naturalHeight,
        inForm: !!img.closest('form'),
        inAssistant: !!img.closest('[data-message-author-role="assistant"]')
    }));

    // 2. Composer state
    const composerImg = Array.from(document.querySelectorAll('form img, [data-testid*="attachment"] img')).map(img => ({
        src: img.src ? img.src.substring(0, 100) : '',
        alt: img.alt
    }));

    return {
        assistantImgsCount: assistantImgs.length,
        assistantImgs: assistantImgs,
        composerImgsCount: composerImg.length,
        composerImgs: composerImg
    };
})()
"""

res = send("Runtime.evaluate", {"expression": inspect_js, "returnByValue": True}, sid=sess)
print(json.dumps(res.get("result", {}).get("result", {}).get("value"), indent=2))
ws.close()
