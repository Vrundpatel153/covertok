from PIL import Image

g1 = [
    "assets/products/premium-tempered-glass-screen-protector-with-easy-installation-kit/ultra-clear/01_packshot.webp",
    "assets/products/premium-tempered-glass-screen-protector-with-easy-installation-kit/showcase/01_model.webp",
    "assets/products/premium-tempered-glass-screen-protector-with-easy-installation-kit/showcase/02_angle.webp",
    "assets/products/premium-tempered-glass-screen-protector-with-easy-installation-kit/showcase/03_quality.webp",
    "assets/products/premium-tempered-glass-screen-protector-with-easy-installation-kit/showcase/04_feature.webp",
    "assets/products/premium-tempered-glass-screen-protector-with-easy-installation-kit/showcase/05_marketing.webp"
]

g2 = [
    "assets/products/premium-matte-frosted-privacy-tempered-glass-screen-protector/matte-privacy/01_packshot.webp",
    "assets/products/premium-matte-frosted-privacy-tempered-glass-screen-protector/showcase/01_model.webp",
    "assets/products/premium-matte-frosted-privacy-tempered-glass-screen-protector/showcase/02_angle.webp",
    "assets/products/premium-matte-frosted-privacy-tempered-glass-screen-protector/showcase/03_quality.webp",
    "assets/products/premium-matte-frosted-privacy-tempered-glass-screen-protector/showcase/04_feature.webp",
    "assets/products/premium-matte-frosted-privacy-tempered-glass-screen-protector/showcase/05_marketing.webp"
]

def make_sheet(imgs, out_p):
    comp = Image.new('RGB', (6 * 400, 400), (255, 255, 255))
    for i, p in enumerate(imgs):
        im = Image.open(p).convert('RGB').resize((400, 400))
        comp.paste(im, (i * 400, 0))
    comp.save(out_p, quality=85)

make_sheet(g1, "scripts/glass_ultra_clear_sheet.jpg")
make_sheet(g2, "scripts/glass_privacy_sheet.jpg")
print("Saved glass sheets")
