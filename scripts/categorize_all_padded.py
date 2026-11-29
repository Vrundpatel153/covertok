import json

with open('scripts/all_padded_photos.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

print(f"Total entries in all_padded_photos.json: {len(items)}")

# We want to identify:
# 1. Images where the content is a real photograph (has non-white background, e.g. corners of content are NOT pure white)
# 2. Images where content is a packshot on pure white (isolated product floating on white)

photo_list = []
packshot_list = []

for item in items:
    p = item['path']
    bbox = item['bbox']
    pads = item['pads']
    
    # Let's inspect the corner color of the content in the original image
    from PIL import Image
    import numpy as np
    try:
        im = Image.open(p).convert('RGB')
        arr = np.array(im)
        x1, y1, x2, y2 = bbox
        
        # Sample inside corners
        tl = arr[min(y1 + 10, y2), min(x1 + 10, x2)].mean()
        tr = arr[min(y1 + 10, y2), max(x1, x2 - 10)].mean()
        bl = arr[max(y1, y2 - 10), min(x1 + 10, x2)].mean()
        br = arr[max(y1, y2 - 10), max(x1, x2 - 10)].mean()
        
        # If at least one inside corner is non-white (< 240), it's a photograph!
        # If all 4 inside corners are pure white (> 245), it's a centered packshot on white!
        corners = [tl, tr, bl, br]
        non_white_corners = sum(1 for c in corners if c < 240)
        
        item['corners'] = [float(c) for c in corners]
        item['nw_corners'] = non_white_corners
        
        if non_white_corners >= 1:
            photo_list.append(item)
        else:
            packshot_list.append(item)
    except Exception as e:
        pass

print(f"Real Photographs with white borders: {len(photo_list)}")
print(f"Packshots on pure white: {len(packshot_list)}")

with open('scripts/real_photo_issues.json', 'w', encoding='utf-8') as f:
    json.dump(photo_list, f, indent=2)

print("\n--- SAMPLE REAL PHOTO ISSUES ---")
for x in photo_list[:30]:
    print(f"{x['product']}: {x['path']} pads={x['pads']} nw_corners={x['nw_corners']}")
