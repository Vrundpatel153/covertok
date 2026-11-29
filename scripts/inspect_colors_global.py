import json
import re

with open('assets/products_data.js', 'r', encoding='utf-8') as f:
    content = f.read()

match = re.search(r'window\.CovertokProducts\s*=\s*window\.PRODUCTS_DATA\s*=\s*(\[.*?\]);', content, re.DOTALL)
products = json.loads(match.group(1))

for p in products:
    title = p.get('title', '')
    handle = p.get('handle', '')
    if any(k in title.lower() for k in ['bear', 'bowknot', 'lip balm', 'heart', 'crossbody', 'magnetic', 'leather', 'aluminium']):
        print(f"=== {title} ({handle}) ===")
        print(f"  primary_image: {p.get('primary_image')}")
        for c in p.get('colors', []):
            print(f"    color: name='{c.get('name')}', hex='{c.get('hex')}', img='{c.get('image')}'")
