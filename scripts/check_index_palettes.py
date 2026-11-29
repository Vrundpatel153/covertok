import json
from bs4 import BeautifulSoup

soup = BeautifulSoup(open("index.html", "r", encoding="utf-8").read(), "html.parser")

card_classes = ["drop-3d-card", "product-card", "col-prod-card", "luxury-card"]
found_cards = []

for cls in card_classes:
    for c in soup.find_all(class_=cls):
        found_cards.append((cls, c))

missing = []
for cls, c in found_cards:
    pal = c.find(class_="product-color-palette")
    title_el = c.find(class_="drop-title") or c.find(class_="product-name") or c.find(class_="card-product-title")
    title = title_el.get_text(strip=True) if title_el else "unknown"
    if not pal:
        missing.append((cls, title))

print(f"Total cards checked in index.html: {len(found_cards)}")
print(f"Cards with color palette: {len(found_cards) - len(missing)}")
print(f"Cards missing palette: {len(missing)}")
for cls, m in missing:
    print(f" - [{cls}] missing: {m}")
