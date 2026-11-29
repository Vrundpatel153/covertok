import json

with open('assets/products_data.js', 'r', encoding='utf-8') as f:
    text = f.read()

prefix = 'window.CovertokProducts = window.PRODUCTS_DATA = '
raw_json = text[len(prefix):].rstrip().rstrip(';')
products = json.loads(raw_json)

targets = [
    'premium-bowknot-phone-case-with-detachable-pearl-bracelet',
    'luxury-quilted-crossbody-wallet-phone-case-copy-1',
    'magsafe-compatible-transparent-iphone-case-ultra-clear-shockproof-back-cover-with-magnetic-ring'
]

for p in products:
    if p.get('handle') in targets:
        print('=== ' + p.get('handle') + ' ===')
        print('primary_image:', p.get('primary_image'))
        print('colors:')
        for i, c in enumerate(p.get('colors', [])):
            print(f"  [{i}] name={c.get('name')}, hex={c.get('hex')}, image={c.get('image')}")
