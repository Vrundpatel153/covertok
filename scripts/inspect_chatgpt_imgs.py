import websocket, json, time, os

port_file = r'C:\Users\vrund\AppData\Local\Google\Chrome\User Data\DevToolsActivePort'
lines = open(port_file).read().splitlines()
ws = websocket.create_connection(f"ws://127.0.0.1:{lines[0]}{lines[1]}", timeout=15)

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

query_js = """
(function() {
    const imgs = Array.from(document.querySelectorAll('img')).map(i => ({
        src: i.src ? i.src.substring(0, 100) : '',
        alt: i.alt,
        width: i.width,
        naturalWidth: i.naturalWidth,
        parentTag: i.parentElement ? i.parentElement.tagName : '',
        parentClasses: i.parentElement ? i.parentElement.className : ''
    }));
    return imgs;
})()
"""

res = send("Runtime.evaluate", {"expression": query_js, "returnByValue": True}, sid=sess)
print(json.dumps(res.get("result", {}).get("result", {}).get("value"), indent=2))
ws.close()
