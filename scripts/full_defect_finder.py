import json, os, sys
from PIL import Image
import numpy as np

sys.stdout.reconfigure(line_buffering=True)

with open('assets/products_data.json', 'r', encoding='utf-8') as f:
    products = json.load(f)

defects = []
processed = 0

for p in products:
    title = p.get('title')
    handle = p.get('handle')
    cat = p.get('category')
    colors = p.get('colors', [])
    images = p.get('images', [])
    showcase = p.get('showcase') or []

    all_imgs = set(images + showcase)
    for c in colors:
        c_img = c.get('image') or c.get('img')
        if c_img:
            all_imgs.add(c_img)
        if Array_imgs := c.get('images'):
            for ai in Array_imgs:
                all_imgs.add(ai)

    for img_path in sorted(all_imgs):
        processed += 1
        if not os.path.exists(img_path):
            defects.append({'title': title, 'path': img_path, 'type': 'FILE_NOT_FOUND', 'detail': ''})
            continue

        try:
            im = Image.open(img_path).convert('RGBA')
            w, h = im.size
            arr = np.array(im)

            is_packshot = 'packshot' in img_path.lower() or '01_' in img_path.lower()
            if is_packshot:
                c_tl = float(arr[:10, :10, :3].mean())
                c_tr = float(arr[:10, -10:, :3].mean())
                c_bl = float(arr[-10:, :10, :3].mean())
                c_br = float(arr[-10:, -10:, :3].mean())
                if any(c < 235 for c in [c_tl, c_tr, c_bl, c_br]):
                    defects.append({'title': title, 'path': img_path, 'type': 'DIRTY_CORNERS', 'detail': f'TL={c_tl:.0f}, TR={c_tr:.0f}, BL={c_bl:.0f}, BR={c_br:.0f}'})

                top_edge = int(np.sum((arr[0, :, :3] < 240)))
                bottom_edge = int(np.sum((arr[-1, :, :3] < 240)))
                left_edge = int(np.sum((arr[:, 0, :3] < 240)))
                right_edge = int(np.sum((arr[:, -1, :3] < 240)))
                
                if left_edge > 10 or right_edge > 10 or top_edge > 10:
                    defects.append({'title': title, 'path': img_path, 'type': 'CUTOFF_EDGE', 'detail': f'L={left_edge}, R={right_edge}, T={top_edge}'})

            gray = arr[:, :, :3].mean(axis=2)
            col_means = gray.mean(axis=0)
            col_diffs = np.abs(np.diff(col_means))
            if np.max(col_diffs) > 55:
                defects.append({'title': title, 'path': img_path, 'type': 'VERTICAL_SPLIT_SEAM', 'detail': f'max_diff={float(np.max(col_diffs)):.1f}'})

        except Exception as e:
            defects.append({'title': title, 'path': img_path, 'type': 'ERROR', 'detail': str(e)})

with open('scripts/all_detected_defects.json', 'w', encoding='utf-8') as f:
    json.dump(defects, f, indent=2)

print(f'Done! Processed {processed} images. Found {len(defects)} defects. Saved to scripts/all_detected_defects.json')
