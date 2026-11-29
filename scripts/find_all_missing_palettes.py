from bs4 import BeautifulSoup
import json

with open('assets/products_data.js', 'r', encoding='utf-8') as f:
    text = f.read()
prefix = 'window.CovertokProducts = window.PRODUCTS_DATA = '
raw_json = text[len(prefix):].rstrip().rstrip(';')
products = json.loads(raw_json)

def find_prod(text):
    text_l = text.lower()
    for p in products:
        if p.get('title', '').lower() in text_l or text_l in p.get('title', '').lower() or p.get('handle') in text_l:
            return p
    return None

with open('index.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

cards = soup.find_all(lambda el: el.has_attr('class') and any(x in el['class'] for x in ['drop-3d-card', 'pop-slider-card', 'product-card', 'col-prod-card', 'pop-slider-item']))
print(f"Total cards/items found in index.html: {len(cards)}")

missing_palette = []
for idx, card in enumerate(cards):
    palette = card.find('div', class_='product-color-palette')
    title_el = card.find(['h3', 'h4', 'a', 'span'], class_=lambda c: c and any(x in c for x in ['title', 'name']))
    title = title_el.get_text(strip=True) if title_el else f"Card #{idx}"
    
    if not palette:
        prod = find_prod(title)
        colors = prod.get('colors', []) if prod else []
        missing_palette.append({
            'index': idx,
            'title': title,
            'tag': card.name,
            'classes': card.get('class'),
            'colors_count': len(colors),
            'colors': colors,
            'prod_handle': prod.get('handle') if prod else None
        })

print(f"\nItems missing color palette in index.html: {len(missing_palette)}")
for m in missing_palette:
    print(f"- [{m['index']}] {m['tag']} {m['classes']} | Title: {m['title']} | Handle: {m['prod_handle']} | colors={m['colors_count']}: {[c.get('name') for c in m['colors']]}")
