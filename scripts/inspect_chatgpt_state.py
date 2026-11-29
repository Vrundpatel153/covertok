import urllib.request, json, websocket

try:
    with urllib.request.urlopen("http://127.0.0.1:9222/json/list") as response:
        pages = json.loads(response.read().decode())
        chatgpt_page = [p for p in pages if "chatgpt" in p.get("url", "").lower()][0]

    ws_url = chatgpt_page["webSocketDebuggerUrl"]
    ws = websocket.create_connection(ws_url)

    expr = """
    (function() {
        const fileInputs = Array.from(document.querySelectorAll('input[type="file"]'));
        const textarea = document.querySelector('#prompt-textarea') || document.querySelector('textarea');
        const text = textarea ? (textarea.innerText || textarea.value) : '';
        const attachments = Array.from(document.querySelectorAll('[data-testid*="attachment"], [class*="attachment"]'));
        return {
            fileInputsCount: fileInputs.length,
            fileInputAccept: fileInputs.map(f => f.accept),
            textPreview: text.substring(0, 100),
            attachmentsCount: attachments.length,
            url: window.location.href
        };
    })()
    """

    msg = {
        "id": 1,
        "method": "Runtime.evaluate",
        "params": {
            "expression": expr,
            "returnByValue": True
        }
    }
    ws.send(json.dumps(msg))
    res = json.loads(ws.recv())
    print("CDP Result:", json.dumps(res, indent=2))
    ws.close()
except Exception as e:
    print("Error:", e)
