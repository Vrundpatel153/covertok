import urllib.request, json, websocket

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

expr = """
(function() {
    const fileInputs = Array.from(document.querySelectorAll('input[type="file"]'));
    const filesInfo = fileInputs.map(fi => ({
        id: fi.id,
        filesLength: fi.files ? fi.files.length : 0,
        fileName: fi.files && fi.files[0] ? fi.files[0].name : null
    }));
    const blobs = Array.from(document.querySelectorAll('img[src^="blob:"]')).map(img => img.src);
    return {
        filesInfo: filesInfo,
        blobs: blobs,
        bodyText: document.body.innerText.substring(0, 300)
    };
})()
"""

res = send("Runtime.evaluate", {"expression": expr, "returnByValue": True}, cmd_id=20)
print(json.dumps(res, indent=2))
ws.close()
