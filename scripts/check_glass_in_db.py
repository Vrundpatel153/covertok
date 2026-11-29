import json

with open("assets/products_data.js", "r", encoding="utf-8") as f:
    text = f.read()
start = text.find("[")
end = text.rfind("]") + 1
products = json.loads(text[start:end])

for p in products:
    if "glass" in p.get("handle", "") or "tempered" in p.get("handle", ""):
        print(f"ID: {p['id']}, Handle: {p['handle']}, Title: {p['title']}")
        print(f"  Primary: {p.get('primary_image')}")
        print(f"  Images: {p.get('images', [])[:3]}")
        print(f"  Showcase: {p.get('showcase', [])}")
        print(f"  Colors: {p.get('colors', [])}")
