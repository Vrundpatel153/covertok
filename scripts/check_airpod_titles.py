import json

with open("assets/products_data.js", "r", encoding="utf-8") as f:
    text = f.read()
start = text.find("[")
end = text.rfind("]") + 1
products = json.loads(text[start:end])

airpods = [p for p in products if p.get("category") == "airpod-covers"]
for p in airpods:
    print(f"ID: {p['id']}, Handle: {p['handle']}, Title: {p['title']}")
    print(f"  Primary: {p.get('primary_image')}")
    print(f"  Colors ({len(p.get('colors', []))}): {[c.get('name') for c in p.get('colors', [])]}")
    for c in p.get("colors", []):
        print(f"    - {c.get('name')}: {c.get('image')}")
