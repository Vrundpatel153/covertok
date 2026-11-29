from PIL import Image

p1 = "assets/products/crystal-butterfly-beaded-phone-charm/ocean-butterfly/01_packshot.webp"
p2 = "assets/products/crystal-butterfly-beaded-phone-charm/ocean-butterfly/02_lifestyle.webp"

im1 = Image.open(p1)
im2 = Image.open(p2)

print("01_packshot:", im1.size, im1.mode)
print("02_lifestyle:", im2.size, im2.mode)

# Save preview
comp = Image.new('RGB', (1000, 500), (255, 255, 255))
comp.paste(im1.resize((500, 500)), (0, 0))
comp.paste(im2.resize((500, 500)), (500, 0))
comp.save("scripts/ocean_butterfly_preview.jpg")
