import json

with open('assets/products_data.json', 'r', encoding='utf-8') as f:
    products = json.load(f)

print(f'Checking {len(products)} products across all variants for PDP gallery count...\n')
low_gallery = []

for p in products:
    images = p.get('images', [])
    showcase = p.get('showcase') or []
    colors = p.get('colors', [])
    if not colors:
        colors = [{'name': 'Default', 'img': p.get('primary_image')}]
        
    for c in colors:
        c_name = c.get('name')
        c_img = c.get('image') or c.get('img')
        colorImgs = []
        if c_img:
            colorImgs.append(c_img)
        if len(colorImgs) == 0:
            if p.get('primary_image'):
                colorImgs.append(p.get('primary_image'))
            elif images:
                colorImgs.append(images[0])
                
        if showcase:
            for s in showcase:
                if s not in colorImgs:
                    colorImgs.append(s)
        else:
            for img in images:
                if img not in colorImgs:
                    colorImgs.append(img)
                    
        if len(colorImgs) < 5:
            low_gallery.append((p.get('title'), p.get('category'), c_name, len(colorImgs)))

print(f'Total product variants with < 5 images: {len(low_gallery)}')
for item in low_gallery:
    print(f'  {item[0]} [{item[1]}] - Color: {item[2]} -> {item[3]} images')
