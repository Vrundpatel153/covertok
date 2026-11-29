import os
from PIL import Image

for name in ['01_extra', '02_extra', '04_extra', '09_extra']:
    p_webp = f'assets/products/crystal-studded-luxe-case-orange/extra/{name}.webp'
    p_png = f'assets/products/crystal-studded-luxe-case-orange/extra/{name}.png'
    im = Image.open(p_webp)
    print(f"{name}: size={im.size}, webp_bytes={os.path.getsize(p_webp)}, png_bytes={os.path.getsize(p_png)}")
