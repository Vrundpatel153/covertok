import json

with open('assets/products_data.js', 'r', encoding='utf-8') as f:
    txt = f.read()

prefix = 'window.CovertokProducts = window.PRODUCTS_DATA = '
products = json.loads(txt[len(prefix):].strip().rstrip(';'))

for p in products:
    h = p.get('handle', '')
    t = p.get('title', '')
    if 'bear' in h.lower() or 'bear' in t.lower():
        print(f"Handle: {h}")
        print(f"  Title: {t}")
        print(f"  Price: {p.get('price')} / {p.get('original_price')} (-{p.get('discount_percent')}%)")
        print(f"  Primary: {p.get('primary_image')}")
        print(f"  Colors: {[c.get('name') for c in p.get('colors', [])]}")
