from PIL import Image

imgs = [
    "assets/products/pastel-beaded-phone-charm/pastel-rainbow/01_packshot.webp",
    "assets/products/pastel-beaded-phone-charm/extra/01_extra.webp",
    "assets/products/pastel-beaded-phone-charm/extra/02_extra.webp",
    "assets/products/pastel-beaded-phone-charm/extra/03_extra.webp"
]

comp = Image.new('RGB', (2000, 500), (255, 255, 255))
for idx, p in enumerate(imgs):
    im = Image.open(p).convert('RGB').resize((500, 500))
    comp.paste(im, (idx * 500, 0))

comp.save("scripts/pastel_charm_sheet.jpg")
print("Saved scripts/pastel_charm_sheet.jpg")
