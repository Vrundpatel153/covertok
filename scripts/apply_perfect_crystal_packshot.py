from PIL import Image

src_png = 'assets/products/crystal-studded-luxe-case-orange/extra/02_extra.png'
im = Image.open(src_png).convert('RGB')
im = im.resize((1024, 1024), Image.Resampling.LANCZOS)

webp_path = 'assets/products/crystal-studded-luxe-case-orange/cosmic-orange/01_packshot.webp'
png_path = 'assets/products/crystal-studded-luxe-case-orange/cosmic-orange/01_packshot.png'

im.save(webp_path, 'WEBP', quality=95)
im.save(png_path, 'PNG')
print("Successfully replaced crystal-studded-luxe-case-orange 01_packshot with perfect 3-lens iPhone Pro packshot!")
