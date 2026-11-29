import json, os
from PIL import Image

with open('assets/products_data.js', 'r', encoding='utf-8') as f:
    text = f.read()

prefix = 'window.CovertokProducts = window.PRODUCTS_DATA = '
raw_json = text[len(prefix):].rstrip().rstrip(';')
products = json.loads(raw_json)

cases = [p for p in products if p.get('category') == 'iphone-cases' or 'iphone-cases' in p.get('collections', [])]

for c in cases:
    h = c.get('handle')
    extra_dir = f'assets/products/{h}/extra'
    files = sorted([f for f in os.listdir(extra_dir) if f.endswith('.webp')])
    print(f"{h}: {len(files)} extra files -> {files[:3]}")
