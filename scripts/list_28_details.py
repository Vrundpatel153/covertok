import json

with open('assets/products_data.js', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('[')
json_text = text[idx:].rstrip(';\n ')
data = json.loads(json_text)

covers_28 = [p for p in data if p.get('category') == 'iphone-cases']

for i, p in enumerate(covers_28):
    print(f"{i+1}. Handle: {p['handle']}")
    print(f"   Title: {p['title']}")
    colors = [c['name'] for c in p.get('colors', [])]
    print(f"   Colors: {colors}")
