import json

with open('assets/products_data.json', 'r', encoding='utf-8') as f:
    products = json.load(f)

# Update Bear
bear = next((p for p in products if 'quilted-crossbody-wallet-phone-case-copy-1' in p.get('handle', '')), None)
if bear:
    for c in bear.get('colors', []):
        if c.get('name') == 'Black':
            c['image'] = 'assets/products/luxury-quilted-crossbody-wallet-phone-case-copy-1/black/01_packshot.webp'
            c['images'] = ['assets/products/luxury-quilted-crossbody-wallet-phone-case-copy-1/black/01_packshot.webp']
            print('Updated Bear Black color')

# Update Bowknot
bowknot = next((p for p in products if 'bowknot' in p.get('handle', '')), None)
if bowknot:
    for c in bowknot.get('colors', []):
        if c.get('name') == 'Black':
            c['image'] = 'assets/products/premium-bowknot-phone-case-with-detachable-pearl-bracelet/black/01_packshot.webp'
            c['images'] = ['assets/products/premium-bowknot-phone-case-with-detachable-pearl-bracelet/black/01_packshot.webp']
            print('Updated Bowknot Black color')

# Update Transparent Magnetic
trans = next((p for p in products if 'transparent-magnetic-wireless' in p.get('handle', '')), None)
if trans:
    trans['primary_image'] = 'assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.webp'
    for c in trans.get('colors', []):
        if 'orange' in c.get('name', '').lower():
            c['image'] = 'assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.webp'
            c['images'] = ['assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.webp']
        elif 'blue' in c.get('name', '').lower():
            c['image'] = 'assets/products/transparent-magnetic-wireless-charging-phone-case/dark-blue/01_packshot.webp'
            c['images'] = ['assets/products/transparent-magnetic-wireless-charging-phone-case/dark-blue/01_packshot.webp']
    print('Updated Transparent Magnetic colors')

# Save assets/products_data.json
with open('assets/products_data.json', 'w', encoding='utf-8') as f:
    json.dump(products, f, indent=2, ensure_ascii=False)

# Save assets/products_data.js
with open('assets/products_data.js', 'w', encoding='utf-8') as f:
    f.write('window.CovertokProducts = ' + json.dumps(products, indent=2, ensure_ascii=False) + ';\n')

# Save assets/covertok_live_products.json
with open('assets/covertok_live_products.json', 'w', encoding='utf-8') as f:
    json.dump(products, f, indent=2, ensure_ascii=False)

# Save covertok_official_all_products.json
with open('covertok_official_all_products.json', 'w', encoding='utf-8') as f:
    json.dump(products, f, indent=2, ensure_ascii=False)

print('All 4 product database files 100% synchronized!')
