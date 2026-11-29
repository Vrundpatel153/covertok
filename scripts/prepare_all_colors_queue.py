import os, sys, json, time, re
import urllib.request
import websocket
from PIL import Image

PRODUCTS_DATA_PATH = "assets/products_data.js"
MANIFEST_PATH = "scripts/all_colors_manifest.json"

def get_color_slug(name):
    slug = name.lower().strip()
    slug = re.sub(r"[^a-z0-9]+", "-", slug)
    return slug.strip("-")

def build_manifest():
    with open(PRODUCTS_DATA_PATH, "r", encoding="utf-8") as f:
        raw = f.read()
    start = raw.find("[")
    end = raw.rfind("]") + 1
    data = json.loads(raw[start:end])
    iphone_cases = [p for p in data if p.get("category") == "iphone-cases"]

    queue = []
    for prod_idx, p in enumerate(iphone_cases, 1):
        handle = p.get("handle")
        title = p.get("title")
        colors = p.get("colors", [])
        if not colors:
            colors = [{"name": "Default", "image": p.get("primary_image")}]

        for col_idx, col in enumerate(colors, 1):
            col_name = col.get("name")
            col_slug = get_color_slug(col_name)
            packshot = col.get("image") or p.get("primary_image")

            # Check if packshot exists on disk
            if not os.path.exists(packshot):
                # Check alternative paths
                alt_png = packshot.replace(".webp", ".png")
                if os.path.exists(alt_png):
                    packshot = alt_png

            out_dir = os.path.join("assets", "products", handle, col_slug, "showcase")
            queue.append({
                "prod_num": prod_idx,
                "total_prods": len(iphone_cases),
                "handle": handle,
                "title": title,
                "color_name": col_name,
                "color_slug": col_slug,
                "packshot": packshot,
                "out_dir": out_dir,
                "images": [
                    {"name": "01_model", "type": "model", "label": "Model in Hand"},
                    {"name": "02_angle", "type": "angle", "label": "45-Degree Angle Profile"},
                    {"name": "03_quality", "type": "quality", "label": "Macro Craftsmanship & Texture"},
                    {"name": "04_feature", "type": "feature", "label": "Protection & Design Defense"},
                    {"name": "05_marketing", "type": "marketing", "label": "Commercial Lifestyle Flatlay"}
                ]
            })

    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        json.dump(queue, f, indent=2)
    print(f"Manifest created with {len(queue)} color variants across {len(iphone_cases)} products.")
    return queue

if __name__ == "__main__":
    build_manifest()
