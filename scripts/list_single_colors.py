import json

with open('assets/products_data.js', 'r', encoding='utf-8') as f:
    text = f.read()

prefix = 'window.CovertokProducts = window.PRODUCTS_DATA = '
raw_json = text[len(prefix):].rstrip().rstrip(';')
products = json.loads(raw_json)

single_color = [p for p in products if p.get('colors') and len(p.get('colors')) == 1]
no_color = [p for p in products if not p.get('colors') or len(p.get('colors')) == 0]
multi_color = [p for p in products if p.get('colors') and len(p.get('colors')) > 1]

print(f"Total products: {len(products)}")
print(f"Multi-color (> 1): {len(multi_color)}")
print(f"Single-color (== 1): {len(single_color)}")
print(f"No colors (== 0): {len(no_color)}")

print("\n--- SINGLE COLOR PRODUCTS ---")
for p in single_color:
    c = p['colors'][0]
    print(f"- {p.get('handle')}: {c.get('name')} | hex={c.get('hex')} | img={c.get('image')}")

if no_color:
    print("\n--- NO COLOR PRODUCTS ---")
    for p in no_color:
        print(f"- {p.get('handle')}: {p.get('title')}")
