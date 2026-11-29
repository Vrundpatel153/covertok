from PIL import Image

imgs = [
    "assets/products/pink-beaded-heart-phone-charm/blush-pink/01_packshot.webp",
    "assets/products/pink-beaded-heart-phone-charm/extra/01_extra.webp",
    "assets/products/pink-beaded-heart-phone-charm/extra/02_extra.webp",
    "assets/products/pink-beaded-heart-phone-charm/extra/03_extra.webp"
]

comp = Image.new('RGB', (2000, 500), (255, 255, 255))
for idx, p in enumerate(imgs):
    im = Image.open(p).convert('RGB').resize((500, 500))
    comp.paste(im, (idx * 500, 0))

comp.save("scripts/pink_charm_sheet.jpg")
print("Saved scripts/pink_charm_sheet.jpg")
