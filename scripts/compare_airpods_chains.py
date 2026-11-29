from PIL import Image

colors = ['aqua-blue', 'classic-white', 'hot-pink', 'lime-green', 'neon-orange', 'neon-pink']
base = "assets/products/glow-sand-airpods-cases-playful-luminous"

comp = Image.new('RGB', (600 * len(colors), 600), (255, 255, 255))
for idx, c in enumerate(colors):
    p = f"{base}/{c}/01_packshot.webp"
    im = Image.open(p).convert('RGB').resize((600, 600))
    comp.paste(im, (idx * 600, 0))

comp.save("scripts/glow_sand_airpods_comparison.jpg", quality=90)
print("Saved scripts/glow_sand_airpods_comparison.jpg")
