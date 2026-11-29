import json

with open('scripts/extracted_mobile_covers.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

for handle, d in data.items():
    specs = d.get('specs', {})
    feats = d.get('features', [])
    print(f"=== {handle} ===")
    print(f"Title: {d.get('title')}")
    print(f"Specs: {specs}")
    print(f"Features count: {len(feats)}")
    for f in feats[:3]:
        print(f"  - {f.get('title')}: {f.get('subtitle')}")
    print()
