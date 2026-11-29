import json
import os
from PIL import Image

with open("assets/products_data.js", "r", encoding="utf-8") as f:
    text = f.read()
start = text.find("[")
end = text.rfind("]") + 1
products = json.loads(text[start:end])

results = {
    "only_1_or_2_images_in_pdp": [],
    "airpod_cases_inconsistencies": [],
    "cut_off_or_cropped_images": [],
    "broken_or_missing_images": [],
    "summary_by_category": {}
}

for p in products:
    cat = p.get("category")
    results["summary_by_category"].setdefault(cat, {"total": 0, "issues": 0})
    results["summary_by_category"][cat]["total"] += 1
    
    handle = p.get("handle")
    title = p.get("title")
    colors = p.get("colors", [])
    
    # Check PDP gallery count per color
    has_issue = False
    for c in colors:
        c_imgs = c.get("images", [])
        if len(c_imgs) <= 1:
            results["only_1_or_2_images_in_pdp"].append({
                "product": title,
                "handle": handle,
                "category": cat,
                "color": c.get("name"),
                "count": len(c_imgs),
                "images": c_imgs
            })
            has_issue = True
            
    # Check every image file
    for c in colors:
        for img_path in c.get("images", []):
            if not os.path.exists(img_path):
                results["broken_or_missing_images"].append({"product": title, "path": img_path})
                has_issue = True
            else:
                try:
                    with Image.open(img_path) as im:
                        w, h = im.size
                        # Check if extreme aspect ratio
                        if w / h < 0.65 or w / h > 1.35:
                            results["cut_off_or_cropped_images"].append({
                                "product": title,
                                "handle": handle,
                                "color": c.get("name"),
                                "path": img_path,
                                "size": f"{w}x{h}",
                                "reason": "unusual aspect ratio (crop/cut-off)"
                            })
                            has_issue = True
                except Exception as e:
                    results["broken_or_missing_images"].append({"product": title, "path": img_path, "error": str(e)})
                    has_issue = True
                    
    if has_issue:
        results["summary_by_category"][cat]["issues"] += 1

print(f"Products with PDP galleries having <= 1 image per color: {len(results['only_1_or_2_images_in_pdp'])}")
print(f"Images with weird aspect ratio or cropping: {len(results['cut_off_or_cropped_images'])}")
print(f"Broken or missing images: {len(results['broken_or_missing_images'])}")

with open("scripts/deep_catalog_audit_results.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)

print("\nSummary by category:")
for cat, stats in results["summary_by_category"].items():
    print(f" - {cat}: {stats['issues']}/{stats['total']} products have gallery issues")
