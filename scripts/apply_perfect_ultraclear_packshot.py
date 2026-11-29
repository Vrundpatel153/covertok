import os
from PIL import Image

src_png = 'assets/products/ultra-clear-sideless-anti-yellow-back-case/extra/05_extra.png'
im = Image.open(src_png).convert('RGB')
im = im.resize((1024, 1024), Image.Resampling.LANCZOS)

dest_dir = 'assets/products/ultra-clear-sideless-anti-yellow-back-case/crystal-clear'
webp_path = os.path.join(dest_dir, '01_packshot.webp')
png_path = os.path.join(dest_dir, '01_packshot.png')

im.save(webp_path, 'WEBP', quality=95)
im.save(png_path, 'PNG')
print("Successfully applied authentic iPhone-fitted packshot for ultra-clear-sideless-anti-yellow-back-case!")
