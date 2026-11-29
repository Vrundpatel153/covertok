import json

with open('assets/products_data.js', encoding='utf-8') as f:
    text = f.read()

idx = text.find('[')
last_idx = text.rfind(']')
products = json.loads(text[idx:last_idx+1])
phone_cases = [p for p in products if p.get('category') == 'iphone-cases']

case_features_data = {}

for p in phone_cases:
    handle = p.get('handle')
    title = p.get('title')
    specs = p.get('specs', [])
    features = p.get('features', [])
    
    # Extract material, drop rating, magsafe from specs
    material = "Shockproof Hybrid TPU + PC"
    magsafe = None
    drop = "10ft Military Drop Protection"
    for s in specs:
        if s.get('label') == 'Material':
            material = s.get('value')
        elif s.get('label') == 'Magnetic Alignment':
            magsafe = s.get('value')
        elif s.get('label') == 'Drop Rating':
            drop = s.get('value')
            
    case_features_data[handle] = {
        'title': title,
        'material': material,
        'drop': drop,
        'magsafe': magsafe,
        'features': features
    }

print(f"Mapped {len(case_features_data)} cases.")
with open('scripts/28_case_features_map.json', 'w', encoding='utf-8') as f:
    json.dump(case_features_data, f, indent=2, ensure_ascii=False)
print("Saved scripts/28_case_features_map.json")
