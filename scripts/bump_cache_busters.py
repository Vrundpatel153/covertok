import re

new_v = '20261129_v49_glow_sand_pearl_bow_minimal_banners'

# 1. assets/catalog.js
with open('assets/catalog.js', 'r', encoding='utf-8') as f:
    cat = f.read()
cat = re.sub(r'const v = [\'"][^\'"]+[\'"];', f"const v = '{new_v}';", cat)
with open('assets/catalog.js', 'w', encoding='utf-8') as f:
    f.write(cat)

# 2. assets/pdp_controller.js
with open('assets/pdp_controller.js', 'r', encoding='utf-8') as f:
    pdp = f.read()
pdp = re.sub(r'const v = [\'"]2026[^\'"]+[\'"];', f"const v = '{new_v}';", pdp)
with open('assets/pdp_controller.js', 'w', encoding='utf-8') as f:
    f.write(pdp)

# 3. HTML files
html_files = [
    'index.html', 'collections.html', 'product.html', 'about.html',
    'contact.html', 'privacy-policy.html', 'refund-policy.html',
    'shipping-policy.html', 'terms-of-service.html', 'combo.html'
]

for hf in html_files:
    with open(hf, 'r', encoding='utf-8') as f:
        content = f.read()
    content = re.sub(r'v=202611\d+_[a-zA-Z0-9_]+', f'v={new_v}', content)
    with open(hf, 'w', encoding='utf-8') as f:
        f.write(content)

print('Cache busters successfully bumped to:', new_v)
