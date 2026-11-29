import json

with open('assets/products_data.js', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('[')
prefix = text[:idx]
data = json.loads(text[idx:].rstrip(';\n '))

handles_to_check = [
    'glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone',
    'magsafe-compatible-transparent-iphone-case-ultra-clear-shockproof-back-cover-with-magnetic-ring',
    'crystal-studded-luxe-case-orange',
    'ultra-clear-sideless-anti-yellow-back-case',
    'bumper-case'
]

modified = False
for p in data:
    h = p['handle']
    if h in handles_to_check:
        imgs = p.get('images', [])
        # check if bare packshots are in imgs
        colors = p.get('colors', [])
        for c in colors:
            c_name = c['name']
            c_img = c.get('image', '')
            bare_img = c_img.replace('01_packshot', '02_packshot_bare')
            import os
            if os.path.exists(bare_img) and bare_img not in imgs:
                imgs.append(bare_img)
                modified = True
                print(f"Added {bare_img} to {h} images")

if modified:
    with open('assets/products_data.js', 'w', encoding='utf-8') as f:
        f.write(prefix + json.dumps(data, indent=2) + ';\n')
    print("Updated assets/products_data.js with bare packshots!")
else:
    print("All bare packshots already registered in products_data.js!")
