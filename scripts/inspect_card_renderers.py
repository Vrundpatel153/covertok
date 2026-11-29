import os, re

files = [
    'assets/catalog.js',
    'assets/home_products.js',
    'assets/popular_choices_controller.js',
    'assets/infinite_row_controller.js',
    'assets/pdp_controller.js'
]

for fp in files:
    print(f"\n==================== {fp} ====================")
    with open(fp, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # search for card rendering functions or related products
    for m in re.finditer(r'(function\s+[a-zA-Z0-9_]*(?:Card|Product|Related|Swatch)[a-zA-Z0-9_]*\s*\([^)]*\)\s*\{|renderRelatedProducts|renderSwatches)', content):
        start = m.start()
        print(f"--- MATCH at {start}: {m.group(0)} ---")
        print(content[start:start+600])
        print("...")
