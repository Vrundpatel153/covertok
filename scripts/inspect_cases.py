import json
import re

with open('assets/products_data.js', 'r', encoding='utf-8') as f:
    content = f.read()

match = re.search(r'window\.CovertokProducts\s*=\s*window\.PRODUCTS_DATA\s*=\s*(\[.*?\]);', content, re.DOTALL)
products = json.loads(match.group(1))
cases = [p for p in products if p.get('category') == 'iphone-cases']

for i in range(7, 23):
    p = cases[i]
    print(f"=== {i+1}. TITLE: {p.get('title')} ===")
    print(f"   handle: {p.get('handle')}")
    print(f"   primary_image: {p.get('primary_image')}")
    for c in p.get('colors', []):
        print(f"     color: {c.get('name')} -> {c.get('image')}")
