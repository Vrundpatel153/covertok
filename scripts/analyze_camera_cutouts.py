import os, json
from PIL import Image
import numpy as np

with open('assets/products_data.js', encoding='utf-8') as f:
    text = f.read()

idx = text.find('[')
last_idx = text.rfind(']')
products = json.loads(text[idx:last_idx+1])
phone_cases = [p for p in products if p.get('category') == 'iphone-cases']

results = []
for i, p in enumerate(phone_cases, 1):
    handle = p.get('handle')
    title = p.get('title')
    primary = p.get('primary_image')
    im = Image.open(primary).convert('RGB')
    w, h = im.size
    
    # Crop camera module region: typically x: 0.25-0.5, y: 0.12-0.35
    cam_crop = im.crop((int(w*0.28), int(h*0.14), int(w*0.48), int(h*0.34)))
    cam_arr = np.array(cam_crop)
    
    # Save a small 100x100 crop of the camera cutout for visual verification
    crop_dir = 'scripts/audit_crops'
    os.makedirs(crop_dir, exist_ok=True)
    cam_crop.resize((150, 150)).save(f'{crop_dir}/{i:02d}_{handle[:25]}.jpg')
    
    # Dark pixels in camera crop (lenses are usually dark < 60)
    dark_pixels = np.sum(cam_arr < 60) / cam_arr.size
    
    # White pixels in camera crop (> 240)
    white_pixels = np.sum(cam_arr > 240) / cam_arr.size
    
    # Center body transparency check (x: 0.35-0.65, y: 0.4-0.7)
    body_crop = im.crop((int(w*0.35), int(h*0.4), int(w*0.65), int(h*0.7)))
    body_arr = np.array(body_crop)
    body_white = np.sum(body_arr > 240) / body_arr.size
    
    results.append({
        'index': i,
        'handle': handle,
        'dark_lens_ratio': round(float(dark_pixels), 3),
        'camera_white_ratio': round(float(white_pixels), 3),
        'body_white_ratio': round(float(body_white), 3)
    })

print(f"{'#':<3} | {'Handle':<45} | {'DarkLens':<8} | {'CamWhite':<8} | {'BodyWhite':<8}")
print("-" * 80)
for r in results:
    print(f"{r['index']:<3} | {r['handle'][:45]:<45} | {r['dark_lens_ratio']:<8} | {r['camera_white_ratio']:<8} | {r['body_white_ratio']:<8}")
