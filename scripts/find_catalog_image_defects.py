import json
import os
from PIL import Image

def load_products():
    with open("assets/products_data.js", "r", encoding="utf-8") as f:
        text = f.read()
    start = text.find("[")
    end = text.rfind("]") + 1
    return json.loads(text[start:end])

products = load_products()

def inspect_image(path):
    if not os.path.exists(path):
        return {"exists": False}
    try:
        with Image.open(path) as im:
            return {
                "exists": True,
                "size": im.size,
                "mode": im.mode,
                "bytes": os.path.getsize(path)
            }
    except Exception as e:
        return {"exists": True, "error": str(e)}

report = []
for p in products:
    p_info = {
        "id": p.get("id"),
        "handle": p.get("handle"),
        "title": p.get("title"),
        "category": p.get("category"),
        "colors": [],
        "defects": []
    }
    
    # Check primary
    prim = p.get("primary_image")
    prim_stat = inspect_image(prim)
    if not prim_stat["exists"]:
        p_info["defects"].append(f"Missing primary image: {prim}")
    elif "size" in prim_stat:
        w, h = prim_stat["size"]
        # Check aspect ratio
        ratio = w / h
        if ratio < 0.6 or ratio > 1.4:
            p_info["defects"].append(f"Primary image unusual aspect ratio {w}x{h} (ratio={ratio:.2f}): {prim}")
            
    # Check each color
    for c in p.get("colors", []):
        c_name = c.get("name")
        c_img = c.get("image")
        c_imgs = c.get("images", [])
        
        stat = inspect_image(c_img)
        c_defects = []
        if not stat["exists"]:
            c_defects.append(f"Missing color packshot: {c_img}")
        elif "size" in stat:
            w, h = stat["size"]
            ratio = w / h
            if ratio < 0.6 or ratio > 1.4:
                c_defects.append(f"Color packshot unusual ratio {w}x{h}: {c_img}")
                
        for extra in c_imgs:
            e_stat = inspect_image(extra)
            if not e_stat["exists"]:
                c_defects.append(f"Missing gallery image: {extra}")
            elif "size" in e_stat:
                w, h = e_stat["size"]
                ratio = w / h
                if ratio < 0.6 or ratio > 1.4:
                    c_defects.append(f"Gallery image unusual ratio {w}x{h}: {extra}")
                    
        p_info["colors"].append({
            "name": c_name,
            "image": c_img,
            "images_count": len(c_imgs),
            "defects": c_defects
        })
        if c_defects:
            p_info["defects"].extend(c_defects)
            
    # Check gallery images count
    if len(p.get("images", [])) < 3:
        p_info["defects"].append(f"Very few total images in gallery ({len(p.get('images', []))} images)")
        
    report.append(p_info)

with open("scripts/catalog_image_issues.json", "w", encoding="utf-8") as f:
    json.dump(report, f, indent=2)

print("Generated scripts/catalog_image_issues.json")
has_defects = [p for p in report if p["defects"]]
print(f"Products with detected structural/ratio defects: {len(has_defects)}")
for p in has_defects[:15]:
    print(f"[{p['category']}] {p['title']}:")
    for d in p["defects"][:3]:
        print(f"  * {d}")
