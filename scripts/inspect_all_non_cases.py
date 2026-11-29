import json
import os

with open("assets/products_data.js", "r", encoding="utf-8") as f:
    text = f.read()
start = text.find("[")
end = text.rfind("]") + 1
products = json.loads(text[start:end])

non_cases = [p for p in products if p.get("category") != "iphone-cases"]
print(f"Total non-iphone-cases products: {len(non_cases)}")

for p in non_cases:
    handle = p.get("handle")
    title = p.get("title")
    cat = p.get("category")
    imgs = p.get("images", [])
    colors = p.get("colors", [])
    prim = p.get("primary_image")
    print(f"\n[{cat}] {title} (handle: {handle})")
    print(f"  Primary: {prim}")
    print(f"  Gallery count in products_data: {len(imgs)}")
    print(f"  Colors: {[c.get('name') for c in colors]}")
    for c in colors:
        print(f"    - {c.get('name')}: img={c.get('image')}, count={len(c.get('images', []))}")
