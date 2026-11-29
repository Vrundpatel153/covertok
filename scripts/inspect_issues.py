import json, os

with open('assets/products_data.json', 'r', encoding='utf-8') as f:
    products = json.load(f)

target_handles = [
    'cute-plush-bear-leather-phone-case',
    'premium-bowknot-phone-case-with-detachable-pearl-bracelet',
    'transparent-magnetic-wireless-charging-phone-case',
    'crystal-butterfly-beaded-phone-charm',
    'glow-sand-airpods-cases-playful-luminous'
]

for handle in target_handles:
    p = next((x for x in products if x.get('handle') == handle or handle in x.get('handle', '')), None)
    if p:
        print(f"=== PRODUCT: {p.get('title')} ({p.get('handle')}) ===")
        print(f"Primary: {p.get('primary_image')}")
        print(f"Images: {p.get('images')}")
        print(f"Showcase: {p.get('showcase')}")
        print("Colors:")
        for c in p.get('colors', []):
            print(f"  Color: {c.get('name')} | hex: {c.get('hex')} | image: {c.get('image')} | img: {c.get('img')} | images: {c.get('images')}")
        print()

print("--- Master folders in Covertok_Product_Images for these: ---")
for f in os.listdir('Covertok_Product_Images'):
    for h in ['Transparent Magnetic', 'Cute Plush Bear', 'Bowknot', 'Crystal Butterfly', 'Glow In The Dark Sand']:
        if h.lower() in f.lower():
            files = os.listdir(os.path.join('Covertok_Product_Images', f))
            print(f"Master folder: '{f}' -> files: {files}")
