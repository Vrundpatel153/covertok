from bs4 import BeautifulSoup
import json

with open('assets/products_data.js', 'r', encoding='utf-8') as f:
    text = f.read()
prefix = 'window.CovertokProducts = window.PRODUCTS_DATA = '
raw_json = text[len(prefix):].rstrip().rstrip(';')
products = json.loads(raw_json)

def find_prod_by_title_or_id(title, prod_id):
    if prod_id:
        p = next((x for x in products if str(x.get('id')) == str(prod_id)), None)
        if p: return p
    t_clean = title.lower().replace('–', '-').replace('\n', ' ')
    for p in products:
        p_t = p.get('title', '').lower().replace('–', '-')
        if p_t in t_clean or t_clean in p_t:
            return p
    return None

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

soup = BeautifulSoup(content, 'html.parser')

cards = soup.find_all(lambda el: el.has_attr('class') and any(x in el['class'] for x in ['drop-3d-card', 'pop-slider-card']))
print(f"Total cards: {len(cards)}")

updated_count = 0
for card in cards:
    palette = card.find('div', class_='product-color-palette')
    if palette:
        continue
        
    title_el = card.find(['h3', 'h4'], class_=lambda c: c and any(x in c for x in ['title', 'name']))
    title = title_el.get_text(strip=True) if title_el else ""
    btn = card.find('button')
    prod_id = card.get('data-product-id') or (btn.get('data-prod-id') or btn.get('data-add-id') if btn else None)
    
    prod = find_prod_by_title_or_id(title, prod_id)
    if not prod or not prod.get('colors'):
        print(f"Skipping {title} (no prod found or no colors)")
        continue
        
    pricing_row = card.find('div', class_=lambda c: c and any(x in c for x in ['drop-pricing-row', 'pop-pricing-row']))
    if not pricing_row:
        print(f"No pricing row in {title}")
        continue
        
    cols = prod.get('colors', [])
    visible = cols[:3]
    remaining = len(cols) - 3
    
    # Generate palette html
    dots_html = []
    for i, c in enumerate(visible):
        dots_html.append(f'<span class="color-dot{ " active" if i == 0 else "" }" data-color-img="{c.get("image", "")}" style="background-color: {c.get("hex", "#18181B")};" title="{c.get("name", "")}"></span>')
    more_html = f'<span class="color-more-pill"><span class="more-pc">+{remaining} more</span><span class="more-mob">+{remaining}</span></span>' if remaining > 0 else ''
    
    palette_tag = soup.new_tag('div', attrs={'class': 'product-color-palette', 'aria-label': 'Available Colors'})
    palette_soup = BeautifulSoup(f'<div class="product-color-palette" aria-label="Available Colors">{"".join(dots_html)}{more_html}</div>', 'html.parser')
    
    pricing_row.append(palette_soup.div)
    print(f"Added palette to [{title}] with {len(cols)} colors ({[c.get('name') for c in cols]})")
    updated_count += 1

print(f"\nTotal palettes added to index.html: {updated_count}")

# Save back if updated
if updated_count > 0:
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(str(soup))
    print("Saved updated index.html!")
