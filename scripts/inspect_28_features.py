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
    f_path = f'assets/products/{h}/showcase/04_feature.webp'
    if os.path.exists(f_path):
        im = Image.open(f_path)
        print(f"{h}: {im.size}, {im.format}")
    else:
        print(f"{h}: MISSING {f_path}")
