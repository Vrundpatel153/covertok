import json

with open('Covertok_Product_Images_Manifest.json', 'r', encoding='utf-8') as f:
    manifest = json.load(f)

for idx, item in enumerate(manifest):
    title = item.get('title', '')
    handle = item.get('handle', '')
    if 'bow' in title.lower() or 'pearl' in title.lower() or 'bow' in handle.lower():
        print(f"[{idx}] handle: {handle} | title: {title}")
        print("  images count:", len(item.get('images', [])))
        for img in item.get('images', [])[:5]:
            print("    ", img)
