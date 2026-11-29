import json

with open('scripts/all_detected_defects.json', 'r', encoding='utf-8') as f:
    defects = json.load(f)

packshot_defects = {}
for d in defects:
    path = d['path']
    if 'packshot' in path.lower() or '/white/' in path or '/black/' in path or '/pink/' in path or '/blue/' in path or '/orange/' in path or '/cosmic-orange/' in path or '/natural-titanium/' in path or '/aqua-blue/' in path or '/classic-white/' in path or '/hot-pink/' in path or '/lime-green/' in path or '/neon-orange/' in path or '/neon-pink/' in path:
        p_name = d['title']
        if p_name not in packshot_defects:
            packshot_defects[p_name] = []
        packshot_defects[p_name].append(d)

print(f"Total products with defective packshot/variant images: {len(packshot_defects)}")
for title, issues in list(packshot_defects.items()):
    print(f"\n{title} ({len(issues)} issues):")
    for iss in issues:
        print(f"  [{iss['type']}] {iss['path']} -> {iss['detail']}")
