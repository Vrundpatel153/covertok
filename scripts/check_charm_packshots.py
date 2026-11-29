from PIL import Image

p1 = "assets/products/crystal-beaded-phone-charm/crystal-glass/01_packshot.webp"
p2 = "assets/products/pastel-beaded-phone-charm/pastel-rainbow/01_packshot.webp"

comp = Image.new('RGB', (1000, 500), (255, 255, 255))
comp.paste(Image.open(p1).convert('RGB').resize((500, 500)), (0, 0))
comp.paste(Image.open(p2).convert('RGB').resize((500, 500)), (500, 0))
comp.save("scripts/charm_compare.jpg")
print("Saved scripts/charm_compare.jpg")
