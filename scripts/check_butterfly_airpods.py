from PIL import Image

p1 = "assets/products/pearl-charm-bow-airpods-cases--copy/pink/01_packshot.webp"
p2 = "assets/products/pearl-charm-bow-airpods-cases--copy/blue/01_packshot.webp"
p3 = "assets/products/pearl-charm-bow-airpods-cases/sweet-pink/01_packshot.webp"
p4 = "assets/products/pearl-charm-bow-airpods-cases/classic-white/01_packshot.webp"

comp = Image.new('RGB', (1600, 400), (255, 255, 255))
for idx, p in enumerate([p1, p2, p3, p4]):
    im = Image.open(p).convert('RGB').resize((400, 400))
    comp.paste(im, (idx * 400, 0))

comp.save("scripts/sheet_pearl_butterfly_airpods.jpg")
print("Saved scripts/sheet_pearl_butterfly_airpods.jpg")
