import json, os, glob

with open('assets/products_data.js', 'r', encoding='utf-8') as f:
    txt = f.read()

prefix = 'window.CovertokProducts = window.PRODUCTS_DATA = '
products = json.loads(txt[len(prefix):].strip().rstrip(';'))

print("=== SEARCHING products_data.js ===")
for p in products:
    title = p.get('title', '')
    handle = p.get('handle', '')
    if 'bear' in title.lower() or 'keychain' in title.lower() or 'plush' in title.lower():
        print(f"Handle: {handle}")
        print(f"  Title: {title}")
        print(f"  Primary: {p.get('primary_image')}")
        print(f"  File exists? {os.path.exists(p.get('primary_image', ''))}")
        print(f"  Colors: {[c.get('name') for c in p.get('colors', [])]}")
        print(f"  Color images exist: {[os.path.exists(c.get('image', '')) for c in p.get('colors', [])]}")

print("\n=== SEARCHING OTHER JSON FILES ===")
for jf in ['covertok_official_all_products.json', 'assets/covertok_live_products.json']:
    if os.path.exists(jf):
        with open(jf, 'r', encoding='utf-8') as f:
            prods = json.load(f)
        for p in prods:
            title = p.get('title', '')
            handle = p.get('handle', '')
            if 'bear' in title.lower() or 'keychain' in title.lower() or 'plush' in title.lower():
                img = p.get('primary_image') or p.get('image') or ''
                print(f"File: {jf} | Handle: {handle} | Title: {title} | Image: {img} | Exists: {os.path.exists(img)}")
