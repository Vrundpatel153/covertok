import json, os

with open('assets/products_data.js', 'r', encoding='utf-8') as f:
    txt = f.read()

prefix = 'window.CovertokProducts = window.PRODUCTS_DATA = '
products = json.loads(txt[len(prefix):].strip().rstrip(';'))

print("=== CHECKING ALL 75 PRODUCTS IN products_data.js ===")
broken_images = []
missing_swatches = []
swatch_mismatches = []

for p in products:
    pid = p.get('id')
    handle = p.get('handle')
    title = p.get('title')
    primary_image = p.get('primary_image')
    colors = p.get('colors', [])
    price = p.get('price')
    orig_price = p.get('original_price')
    discount = p.get('discount_percent')
    
    # 1. Image check
    if not primary_image or not os.path.exists(primary_image):
        broken_images.append((handle, title, primary_image))
    
    # Check all color images
    for c in colors:
        cimg = c.get('image')
        if not cimg or not os.path.exists(cimg):
            broken_images.append((handle + " (color: " + c.get('name', '') + ")", title, cimg))
            
    # 2. Swatches check
    if not colors or len(colors) == 0:
        missing_swatches.append((handle, title))
        
    # 3. Default swatch vs primary image check
    if colors and len(colors) > 0:
        c0 = colors[0]
        # Does colors[0].image match primary_image?
        if c0.get('image') != primary_image:
            # Does ANY color match primary_image?
            matching = [i for i, c in enumerate(colors) if c.get('image') == primary_image]
            swatch_mismatches.append((handle, title, primary_image, c0.get('name'), c0.get('image'), matching))

print(f"Total products: {len(products)}")
print(f"\n1. BROKEN IMAGES ({len(broken_images)}):")
for b in broken_images:
    print(f"   {b[0]} -> {b[2]}")

print(f"\n2. PRODUCTS WITH NO COLORS ({len(missing_swatches)}):")
for m in missing_swatches:
    print(f"   {m[0]} -> {m[1]}")

print(f"\n3. PRODUCTS WHERE colors[0].image != primary_image ({len(swatch_mismatches)}):")
for s in swatch_mismatches:
    print(f"   {s[0]} ({s[1]}):")
    print(f"      Primary: {s[2]}")
    print(f"      Color 0: {s[3]} -> {s[4]}")
    print(f"      Matching color indices: {s[5]}")
