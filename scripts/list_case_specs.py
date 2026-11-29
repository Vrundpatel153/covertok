import json

with open('assets/products_data.js', encoding='utf-8') as f:
    text = f.read()

idx = text.find('[')
last_idx = text.rfind(']')
products = json.loads(text[idx:last_idx+1])
phone_cases = [p for p in products if p.get('category') == 'iphone-cases']

print(f"Total phone cases: {len(phone_cases)}\n")

for i, p in enumerate(phone_cases, 1):
    handle = p.get('handle')
    title = p.get('title')
    features = p.get('features', [])
    specs = p.get('specs', {})
    print(f"{i:2d}. [{handle}] - {title}")
    if specs:
        print(f"    Specs: {list(specs.keys())[:4]}")
    if features:
        print(f"    Features: {features[:3]}")
