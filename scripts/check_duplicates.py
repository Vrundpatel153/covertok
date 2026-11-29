import json

with open('assets/products_data.js', 'r', encoding='utf-8') as f:
    text = f.read()

prefix = 'window.CovertokProducts = window.PRODUCTS_DATA = '
raw_json = text[len(prefix):].rstrip().rstrip(';')
products = json.loads(raw_json)

print(f"Total products: {len(products)}")

for p in products:
    handle = p.get('handle', '')
    title = p.get('title', '')
    primary = p.get('primary_image', '')
    colors = p.get('colors', [])
    
    img_names = [c.get('image', '') for c in colors]
    if len(img_names) > 1 and len(img_names) != len(set(img_names)):
        print(f"\nDUPLICATE IMAGES IN COLORS: {handle} ({title})")
        for i, c in enumerate(colors):
            print(f"   [{i}] {c.get('name')}: {c.get('image')}")
