import os, glob
from PIL import Image

files = sorted(glob.glob('assets/products/*/showcase/04_feature.webp'))

# Let's check each product by generating individual 400x400 thumbnails with their index and handle
out_dir = r'C:\Users\vrund\.gemini\antigravity\brain\bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba\feature_thumbs'
os.makedirs(out_dir, exist_ok=True)

for idx, f in enumerate(files):
    handle = os.path.basename(os.path.dirname(os.path.dirname(f)))
    im = Image.open(f).convert('RGB')
    im.thumbnail((400, 400))
    im.save(os.path.join(out_dir, f"{idx+1:02d}_{handle}.jpg"), quality=80)

print(f"Generated 28 thumbnails in {out_dir}")
