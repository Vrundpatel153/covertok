import json

data = json.load(open('scripts/full_catalog_audit.json', encoding='utf-8'))
all_exact_1254 = True
for p in data['products']:
    dims = [v['dims'] for k, v in p['perspectives'].items() if v['dims']]
    dims_set = set(tuple(d) if isinstance(d, list) else d for d in dims)
    if dims_set != {(1254, 1254)}:
        all_exact_1254 = False
        print(f"Non-standard dims in {p['handle']}: {dims_set}")

print("All generated images are strictly 1:1 square (1254x1254):", all_exact_1254)
