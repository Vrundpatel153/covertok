import glob, re

for f in ['index.html', 'collections.html', 'styles.css', 'assets/home_products.js', 'assets/catalog.js']:
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        c = fp.read()
    for phrase in ['Comfort meets style', 'Made for your style', 'STARTING FROM ₹799', 'STARTING FROM ₹399', 'BANDS', 'COVERS']:
        if phrase in c:
            for m in re.finditer(re.escape(phrase), c):
                idx = m.start()
                print(f"{f}: found '{phrase}' at {idx}")
                print(c[max(0, idx-200):min(len(c), idx+400)])
                print('='*50)
                break
