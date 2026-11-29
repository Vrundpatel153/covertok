import json

with open('scripts/28_case_features_map.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

for handle, d in data.items():
    feats = d.get('features', [])
    feat_titles = [f.get('title', '') for f in feats]
    print(f"{handle[:35]:35} | {d.get('title')[:30]:30} | {len(feats)} feats: {feat_titles[:2]}")
