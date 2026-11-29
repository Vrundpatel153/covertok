import os, glob

files = glob.glob('*.html') + glob.glob('assets/*.js')
for fp in files:
    with open(fp, 'r', encoding='utf-8', errors='ignore') as f:
        c = f.read()
    matches = []
    for term in ['covertok_live_products', 'products_data', 'CovertokProducts', 'covertok_official']:
        if term in c:
            matches.append(term)
    if matches:
        print(f"{fp}: {matches}")
