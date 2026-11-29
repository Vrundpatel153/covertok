import urllib.request, json, websocket

with urllib.request.urlopen("http://127.0.0.1:9222/json/list") as response:
    pages = json.loads(response.read().decode())
    chatgpt_page = [p for p in pages if "chatgpt" in p.get("url", "").lower() and not p.get("url", "").endswith(".js")][0]

ws = websocket.create_connection(chatgpt_page["webSocketDebuggerUrl"])

def send(method, params=None, cmd_id=1):
    ws.send(json.dumps({"id": cmd_id, "method": method, "params": params or {}}))
    while True:
        data = json.loads(ws.recv())
        if data.get("id") == cmd_id:
            return data

res = send("Runtime.evaluate", {
    "expression": """
    (function() {
        const loggedIn = !document.querySelector('a[href*="/login"], button[data-testid*="login"]');
        const loginButtons = Array.from(document.querySelectorAll('a, button')).filter(e => (e.innerText || '').toLowerCase().includes('log in')).map(e => e.outerHTML.substring(0, 100));
        const textarea = document.querySelector('#prompt-textarea');
        const sendBtn = document.querySelector('button[data-testid="send-button"], button[aria-label="Send prompt"]');
        return {
            url: window.location.href,
            loginButtonsCount: loginButtons.length,
            loginButtons: loginButtons,
            hasTextarea: !!textarea,
            hasSendBtn: !!sendBtn,
            title: document.title
        };
    })()
    """,
    "returnByValue": True
}, cmd_id=10)

print(json.dumps(res, indent=2))
ws.close()
