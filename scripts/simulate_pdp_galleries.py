import json
import os

with open("assets/products_data.js", "r", encoding="utf-8") as f:
    text = f.read()
start = text.find("[")
end = text.rfind("]") + 1
products = json.loads(text[start:end])

# Simulate getColorGallery for every product's colors
def simulate_gallery(p, color):
    has_mult = len(p.get("colors", [])) > 1
    color_imgs = []
    if color and color.get("image"):
        color_imgs.append(color["image"])
    if color and color.get("images"):
        for im in color["images"]:
            if im and im not in color_imgs:
                color_imgs.append(im)
    if not color_imgs:
        if p.get("primary_image"):
            color_imgs.append(p["primary_image"])
        elif p.get("images"):
            color_imgs.append(p["images"][0])
            
    showcase_imgs = None
    if color and color.get("showcase"):
        showcase_imgs = color["showcase"]
    elif not has_mult or (p.get("colors") and p["colors"][0]["name"] == color.get("name")):
        showcase_imgs = p.get("showcase")
        
    if showcase_imgs:
        for im in showcase_imgs:
            if im not in color_imgs:
                color_imgs.append(im)
                
    # Old logic:
    # if not has_mult:
    #   for img in p.images: if not in color_imgs and not /extra/: color_imgs.append(img)
    old_imgs = list(color_imgs)
    if not has_mult and p.get("images"):
        for img in p["images"]:
            if img not in old_imgs and "/extra/" not in img:
                old_imgs.append(img)
                
    # If we allow /extra/ or if we have proper showcase:
    new_imgs = list(color_imgs)
    if p.get("images"):
        for img in p["images"]:
            if img not in new_imgs:
                new_imgs.append(img)
                
    return len(old_imgs), len(new_imgs)

single_thumb_prods = []
for p in products:
    colors = p.get("colors", [])
    for c in colors:
        old_cnt, new_cnt = simulate_gallery(p, c)
        if old_cnt <= 1:
            single_thumb_prods.append((p["category"], p["title"], c["name"], old_cnt, new_cnt))

print(f"Total color variants showing ONLY 1 image in current PDP: {len(single_thumb_prods)}")
for cat, title, cname, old_c, new_c in single_thumb_prods[:30]:
    print(f"[{cat}] {title[:32]:32} | {cname:15} | Current PDP: {old_c} imgs -> Available on disk: {new_c} imgs")
