from PIL import Image

for path in [
    'assets/products/crystal-butterfly-beaded-phone-charm/ocean-butterfly/01_packshot.webp',
    'assets/products/crystal-butterfly-beaded-phone-charm/blush-butterfly/01_packshot.webp',
    'assets/products/crystal-beaded-phone-charm/crystal-glass/01_packshot.webp',
    'assets/products/pink-beaded-heart-phone-charm/blush-pink/01_packshot.webp',
    'assets/products/pastel-beaded-phone-charm/pastel-rainbow/01_packshot.webp',
    'assets/products/pearl-phone-charm-with-airplane-bow-design/pearlescent-white/01_packshot.webp',
    'assets/products/cherry-beaded-phone-charm-strap/cherry-red/01_packshot.webp',
    'assets/products/retro-charm-keychain-phone-strap/retro-star/01_packshot.webp'
]:
    try:
        im = Image.open(path)
        print(f"{path}: size={im.size}, corner={im.getpixel((5, 5))}")
    except Exception as e:
        print(f"{path}: ERROR {e}")
