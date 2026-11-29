import os
from PIL import Image

src_path = r'C:\Users\vrund\.gemini\antigravity\brain\bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba\crystal_orange_realistic_model_1795468519139.jpg'
dest_dir = r'assets/products/crystal-studded-luxe-case-orange/showcase'

im = Image.open(src_path).convert('RGB')
im = im.resize((1254, 1254), Image.Resampling.LANCZOS)

webp_path = os.path.join(dest_dir, '01_model.webp')
png_path = os.path.join(dest_dir, '01_model.png')

im.save(webp_path, 'WEBP', quality=95)
im.save(png_path, 'PNG')

print(f"Saved 1254x1254 model image for crystal-studded-luxe-case-orange:")
print(f"  WebP: {webp_path} ({os.path.getsize(webp_path)} bytes)")
print(f"  PNG: {png_path} ({os.path.getsize(png_path)} bytes)")
