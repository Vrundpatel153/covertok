import json

with open('assets/products_data.js', 'r', encoding='utf-8') as f:
    txt = f.read()

prefix = 'window.CovertokProducts = window.PRODUCTS_DATA = '
products = json.loads(txt[len(prefix):].strip().rstrip(';'))

missing_hex = []
for p in products:
    handle = p.get('handle')
    title = p.get('title')
    colors = p.get('colors', [])
    for idx, c in enumerate(colors):
        hex_val = c.get('hex')
        val = c.get('value')
        if not hex_val and not val:
            missing_hex.append((handle, title, idx, c.get('name'), hex_val, val))
        elif hex_val == '#18181B' or hex_val == '#000000':
            # Check if color name is actually black
            cname = c.get('name', '').lower()
            if 'black' not in cname and 'stealth' not in cname and 'dark' not in cname and 'space' not in cname:
                print(f"SUSPICIOUS BLACK HEX on non-black color: {handle} ({title}) -> color '{c.get('name')}' has hex {hex_val}")

print(f"\nMissing hex count: {len(missing_hex)}")
for m in missing_hex:
    print(f"  {m[0]} -> color '{m[3]}' has no hex!")
