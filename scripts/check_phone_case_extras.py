import os, json
from PIL import Image

with open('assets/products_data.js', encoding='utf-8') as f:
    text = f.read()

idx = text.find('[')
last_idx = text.rfind(']')
products = json.loads(text[idx:last_idx+1])
phone_cases = [p for p in products if p.get('category') == 'iphone-cases']

print(f"Auditing extra images for {len(phone_cases)} phone cases:")
for p in phone_cases:
    handle = p.get('handle')
    extra_dir = os.path.join('assets', 'products', handle, 'extra')
    if os.path.exists(extra_dir):
        files = [f for f in os.listdir(extra_dir) if f.endswith('.webp')]
        if files:
            print(f"- {handle}: {len(files)} extra images ({', '.join(files[:4])}...)")
