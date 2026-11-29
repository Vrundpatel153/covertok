import os
from PIL import Image

def make_sheet(imgs, out_path, cols=4, size=(400, 400)):
    if not imgs:
        return
    rows = (len(imgs) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * size[0], rows * size[1]), (255, 255, 255))
    for i, p in enumerate(imgs):
        if os.path.exists(p):
            try:
                im = Image.open(p).convert('RGB').resize(size)
                r = i // cols
                c = i % cols
                sheet.paste(im, (c * size[0], r * size[1]))
            except Exception as e:
                print(f"Error loading {p}: {e}")
    sheet.save(out_path, quality=85)
    print(f"Saved {out_path} ({len(imgs)} images)")

# 1. Butterfly airpods case
bf_imgs = [
    "assets/products/title-butterfly-charm-airpods-case--copy/mocha-brown/01_packshot.webp",
    "assets/products/title-butterfly-charm-airpods-case--copy/caramel-tan/01_packshot.webp",
    "assets/products/title-butterfly-charm-airpods-case--copy/blush-pink/01_packshot.webp",
    "assets/products/title-butterfly-charm-airpods-case--copy/sunshine-yellow/01_packshot.webp",
    "assets/products/title-butterfly-charm-airpods-case--copy/aqua-teal/01_packshot.webp",
    "assets/products/title-butterfly-charm-airpods-case--copy/candy-pink/01_packshot.webp",
]
make_sheet(bf_imgs, "scripts/sheet_butterfly_airpods.jpg", cols=3)

# 2. All charms
charm_imgs = [
    "assets/products/crystal-butterfly-beaded-phone-charm/ocean-butterfly/01_packshot.webp",
    "assets/products/crystal-butterfly-beaded-phone-charm/ocean-butterfly/02_lifestyle.webp",
    "assets/products/crystal-butterfly-beaded-phone-charm/blush-butterfly/01_packshot.webp",
    "assets/products/pastel-beaded-phone-charm/pastel-rainbow/01_packshot.webp",
    "assets/products/crystal-beaded-phone-charm/crystal-glass/01_packshot.webp",
    "assets/products/pink-beaded-heart-phone-charm/blush-pink/01_packshot.webp",
    "assets/products/pearl-phone-charm-with-airplane-bow-design/pearlescent-white/01_packshot.webp"
]
make_sheet(charm_imgs, "scripts/sheet_charms.jpg", cols=4)

# 3. Tempered glass and chargers
glass_charger_imgs = [
    "assets/products/premium-tempered-glass-screen-protector-for-iphone/clear/01_packshot.webp",
    "assets/products/premium-frosted-privacy-tempered-glass-screen-protector-for-iphone/privacy-black/01_packshot.webp",
    "assets/products/magsafe-wireless-charger-usb-c/pure-white/01_packshot.webp",
    "assets/products/3-in-1-wireless-charger-magsafe-compatible-fast-charging-station-for-iphone-16-16-plus-16-pro-16-pro-max-15-15-plus-15-pro-15-pro-max-14-13-12-series-airpods-3rd-2nd-gen-apple-watch-series-9-8-7-6-5-4-se-black/matte-black/01_packshot.webp",
    "assets/products/100w-fast-charging-mini-alloy-car-charger-hidden-dual-port-car-adapter-with-pull-ring-design-for-cigarette-lighter-compact-portable-easy-to-carry-charge/titanium-black/01_packshot.webp",
    "assets/products/39w-7-1a-fast-car-charger-dual-usb-smart-charging-adapter-for-cigarette-lighter-compact-design-high-speed-charging-universal-compatibility/space-grey/01_packshot.webp",
    "assets/products/magnetic-wireless-power-bank-ultra-sleek-5000mah-10000-mah/metallic-silver/01_packshot.webp"
]
make_sheet(glass_charger_imgs, "scripts/sheet_glass_chargers.jpg", cols=4)
