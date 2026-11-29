from bs4 import BeautifulSoup

soup = BeautifulSoup(open("index.html", "r", encoding="utf-8").read(), "html.parser")

cards = soup.find_all(class_=lambda c: c and any(k in c for k in ["pop-slider-card", "drop-3d-card", "col-prod-card", "product-card"]))

missing = []
for c in cards:
    pal = c.find(class_="product-color-palette")
    title_el = c.find(class_=lambda k: k and ("title" in k or "name" in k))
    title = title_el.get_text(strip=True) if title_el else "unknown"
    if not pal:
        missing.append((c.get("class"), title))

print(f"Total cards checked across all sliders/grids in index.html: {len(cards)}")
print(f"Cards with palette: {len(cards) - len(missing)}")
print(f"Cards missing palette: {len(missing)}")
for cls, t in missing:
    print(f" - {cls}: {t}")
