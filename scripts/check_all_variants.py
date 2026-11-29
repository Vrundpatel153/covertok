import json
import os

with open('assets/products_data.js', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('[')
json_text = text[idx:].rstrip(';\n ')
data = json.loads(json_text)

covers_28 = [p for p in data if p.get('category') == 'iphone-cases']

all_variant_images = []
for p in covers_28:
    handle = p['handle']
    title = p['title']
    colors = p.get('colors', [])
    for c in colors:
        c_name = c.get('name')
        c_img = c.get('image')
        exists = os.path.exists(c_img) if c_img else False
        all_variant_images.append({
            'handle': handle,
            'title': title,
            'color': c_name,
            'image': c_img,
            'exists': exists
        })

print(f"Total variant images across 28 covers: {len(all_variant_images)}")
# Check how many images exist
missing = [v for v in all_variant_images if not v['exists']]
print(f"Missing images: {len(missing)}")
for m in missing:
    print("  MISSING:", m)
