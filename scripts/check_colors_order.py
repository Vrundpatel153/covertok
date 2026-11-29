import json

with open('assets/products_data.js', 'r', encoding='utf-8') as f:
    txt = f.read()

prefix = 'window.CovertokProducts = window.PRODUCTS_DATA = '
products = json.loads(txt[len(prefix):].strip().rstrip(';'))

handles = [
    'luxury-quilted-crossbody-wallet-phone-case-copy-1',
    'premium-bowknot-phone-case-with-detachable-pearl-bracelet',
    'luxury-steel-blue-heart-sparkle-phone-case-with-pearl-chain',
    'crystal-studded-luxe-case-orange',
    'transparent-magnetic-wireless-charging-phone-case'
]

for p in products:
    if p.get('handle') in handles:
        print(f"Handle: {p.get('handle')}")
        print(f"Title: {p.get('title')}")
        print(f"Primary Image: {p.get('primary_image')}")
        print("Colors in order:")
        for idx, c in enumerate(p.get('colors', [])):
            print(f"  [{idx}] Name: {c.get('name')}, Hex: {c.get('hex')}, Img: {c.get('image')}")
        print("-" * 50)
