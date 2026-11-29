import json

with open('assets/products_data.js', 'r', encoding='utf-8') as f:
    text = f.read()

prefix = 'window.CovertokProducts = window.PRODUCTS_DATA = '
raw_json = text[len(prefix):].rstrip().rstrip(';')
products = json.loads(raw_json)

for p in products:
    handle = p.get('handle')
    
    # 1. Premium Bowknot Phone Case
    if handle == 'premium-bowknot-phone-case-with-detachable-pearl-bracelet':
        print('Updating premium-bowknot...')
        # Set primary_image to off-white
        p['primary_image'] = 'assets/products/premium-bowknot-phone-case-with-detachable-pearl-bracelet/off-white/01_packshot.webp'
        # Reorder colors: Off White first, then Pink, Black, Natural Titanium
        colors = p.get('colors', [])
        off_white = next((c for c in colors if c.get('name') == 'Off White'), None)
        pink = next((c for c in colors if c.get('name') == 'Pink'), None)
        black = next((c for c in colors if c.get('name') == 'Black'), None)
        titanium = next((c for c in colors if c.get('name') == 'Natural Titanium'), None)
        
        # Ensure black points to real black packshot
        if black:
            black['image'] = 'assets/products/premium-bowknot-phone-case-with-detachable-pearl-bracelet/black/01_packshot.webp'
            black['images'] = ['assets/products/premium-bowknot-phone-case-with-detachable-pearl-bracelet/black/01_packshot.webp']
        
        reordered = [c for c in [off_white, pink, black, titanium] if c is not None]
        p['colors'] = reordered
        
        # Update images list so primary image is first
        p['images'] = [
            'assets/products/premium-bowknot-phone-case-with-detachable-pearl-bracelet/off-white/01_packshot.webp',
            'assets/products/premium-bowknot-phone-case-with-detachable-pearl-bracelet/pink/01_packshot.webp',
            'assets/products/premium-bowknot-phone-case-with-detachable-pearl-bracelet/black/01_packshot.webp',
            'assets/products/premium-bowknot-phone-case-with-detachable-pearl-bracelet/natural-titanium/01_packshot.webp',
            'assets/products/premium-bowknot-phone-case-with-detachable-pearl-bracelet/showcase/01_model.webp',
            'assets/products/premium-bowknot-phone-case-with-detachable-pearl-bracelet/showcase/02_angle.webp',
            'assets/products/premium-bowknot-phone-case-with-detachable-pearl-bracelet/showcase/03_quality.webp',
            'assets/products/premium-bowknot-phone-case-with-detachable-pearl-bracelet/showcase/04_feature.webp',
            'assets/products/premium-bowknot-phone-case-with-detachable-pearl-bracelet/showcase/05_marketing.webp'
        ]
        
    # 2. Cute Plush Bear Leather Phone Case
    elif handle == 'luxury-quilted-crossbody-wallet-phone-case-copy-1':
        print('Updating luxury-quilted-crossbody-wallet-phone-case-copy-1 (Cute Plush Bear)...')
        p['primary_image'] = 'assets/products/luxury-quilted-crossbody-wallet-phone-case-copy-1/white/01_packshot.webp'
        colors = p.get('colors', [])
        white = next((c for c in colors if c.get('name') == 'White'), None)
        brown = next((c for c in colors if c.get('name') == 'Brown'), None)
        black = next((c for c in colors if c.get('name') == 'Black'), None)
        
        if white:
            white['name'] = 'Cream White'
            white['hex'] = '#F5EBE0'
            white['value'] = '#F5EBE0'
            
        if black:
            black['image'] = 'assets/products/luxury-quilted-crossbody-wallet-phone-case-copy-1/black/01_packshot.webp'
            black['images'] = ['assets/products/luxury-quilted-crossbody-wallet-phone-case-copy-1/black/01_packshot.webp']
            
        reordered = [c for c in [white, brown, black] if c is not None]
        p['colors'] = reordered
        p['images'] = [
            'assets/products/luxury-quilted-crossbody-wallet-phone-case-copy-1/white/01_packshot.webp',
            'assets/products/luxury-quilted-crossbody-wallet-phone-case-copy-1/brown/01_packshot.webp',
            'assets/products/luxury-quilted-crossbody-wallet-phone-case-copy-1/black/01_packshot.webp',
            'assets/products/luxury-quilted-crossbody-wallet-phone-case-copy-1/showcase/01_model.webp',
            'assets/products/luxury-quilted-crossbody-wallet-phone-case-copy-1/showcase/02_angle.webp',
            'assets/products/luxury-quilted-crossbody-wallet-phone-case-copy-1/showcase/03_quality.webp',
            'assets/products/luxury-quilted-crossbody-wallet-phone-case-copy-1/showcase/04_feature.webp',
            'assets/products/luxury-quilted-crossbody-wallet-phone-case-copy-1/showcase/05_marketing.webp'
        ]
        
    # 3. Anti-Yellow MagSafe Transparent iPhone Case
    elif handle == 'magsafe-compatible-transparent-iphone-case-ultra-clear-shockproof-back-cover-with-magnetic-ring':
        print('Updating magsafe-compatible-transparent-iphone-case...')
        p['primary_image'] = 'assets/products/magsafe-compatible-transparent-iphone-case-ultra-clear-shockproof-back-cover-with-magnetic-ring/white/01_packshot.webp'
        colors = p.get('colors', [])
        white = next((c for c in colors if c.get('name') == 'White'), None)
        if white:
            white['name'] = 'Crystal Clear'
            white['hex'] = '#FFFFFF'
            white['value'] = '#FFFFFF'
        # Put crystal clear first
        other_colors = [c for c in colors if c != white]
        p['colors'] = ([white] if white else []) + other_colors

# Write back
new_text = prefix + json.dumps(products, indent=None, ensure_ascii=False) + ';\n'
with open('assets/products_data.js', 'w', encoding='utf-8') as f:
    f.write(new_text)

print('Successfully updated assets/products_data.js!')
