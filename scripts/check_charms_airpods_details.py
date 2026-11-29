import json

with open("assets/products_data.js", "r", encoding="utf-8") as f:
    text = f.read()
start = text.find("[")
end = text.rfind("]") + 1
products = json.loads(text[start:end])

for cat in ["cover-charms", "airpod-covers"]:
    prods = [p for p in products if p.get("category") == cat]
    print(f"\n=================== CATEGORY: {cat} ===================")
    for p in prods:
        print(f"Title: {p['title']}")
        print(f"Handle: {p['handle']}")
        print(f"Primary Image: {p.get('primary_image')}")
        print(f"Total images: {len(p.get('images', []))}")
        print("Images:", p.get('images', []))
        print("Colors:")
        for c in p.get("colors", []):
            print(f"  - {c.get('name')}: img={c.get('image')} | imgs={c.get('images', [])}")
