import websocket, time

websocket.enableTrace(True)
port_file = r'C:\Users\vrund\AppData\Local\Google\Chrome\User Data\DevToolsActivePort'
lines = open(port_file).read().splitlines()
ws_url = f"ws://127.0.0.1:{lines[0]}{lines[1]}"
print(f"Connecting to {ws_url}...")

try:
    ws = websocket.create_connection(ws_url, timeout=10)
    print("Connected successfully!")
    ws.close()
except Exception as e:
    print("Failed with:", type(e), e)
