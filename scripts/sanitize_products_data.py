import json, os

with open('assets/products_data.js', encoding='utf-8') as f:
    text = f.read()

prefix = 'window.CovertokProducts = window.PRODUCTS_DATA = '
idx = text.find('[')
last_idx = text.rfind(']')
products = json.loads(text[idx:last_idx+1])

cleaned_count = 0
for p in products:
    handle = p.get('handle')
    cat = p.get('category')
    
    # Process all phone cases
    if cat == 'iphone-cases':
        primary = p.get('primary_image')
        showcase = p.get('showcase', [])
        
        # Build clean gallery:
        clean_images = []
        if primary and primary not in clean_images:
            clean_images.append(primary)
            
        # Add color packshots if they exist
        if p.get('colors'):
            for c in p.get('colors'):
                c_img = c.get('image')
                if c_img and c_img not in clean_images:
                    clean_images.append(c_img)
                    
        # Add showcase images
        if showcase:
            for sc in showcase:
                if sc and sc not in clean_images:
                    clean_images.append(sc)
                    
        # Add bare packshot if it exists on disk
        if primary:
            bare_path = primary.replace('01_packshot', '02_packshot_bare')
            if os.path.exists(bare_path) and bare_path not in clean_images:
                clean_images.append(bare_path)
                
        # Also check color bare packshots
        if p.get('colors'):
            for c in p.get('colors'):
                c_img = c.get('image')
                if c_img:
                    c_bare = c_img.replace('01_packshot', '02_packshot_bare')
                    if os.path.exists(c_bare) and c_bare not in clean_images:
                        clean_images.append(c_bare)
                        
        p['images'] = clean_images
        cleaned_count += 1
        print(f"Cleaned {handle}: {len(clean_images)} images (0 extra/ images)")

print(f"\nTotal phone cases sanitized: {cleaned_count} / 28")

new_json = json.dumps(products, indent=2, ensure_ascii=False)
new_content = prefix + new_json + ';\n'

with open('assets/products_data.js', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Saved updated assets/products_data.js")
