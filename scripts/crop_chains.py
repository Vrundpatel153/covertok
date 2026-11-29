from PIL import Image

base = "assets/products/glow-sand-airpods-cases-playful-luminous"

cw = Image.open(f"{base}/classic-white/01_packshot.png")
lg = Image.open(f"{base}/lime-green/01_packshot.png")
np = Image.open(f"{base}/neon-pink/01_packshot.png")
no = Image.open(f"{base}/neon-orange/01_packshot.png")
ab = Image.open(f"{base}/aqua-blue/01_packshot.png")

# Crop right sides
crop_cw = cw.crop((720, 380, 890, 780))
crop_lg = lg.crop((720, 380, 890, 780))
crop_np = np.crop((720, 380, 890, 780))
crop_no = no.crop((720, 380, 890, 780))
crop_ab = ab.crop((720, 380, 890, 780))

comp = Image.new('RGB', (170 * 5, 400), (255, 255, 255))
comp.paste(crop_cw, (0, 0))
comp.paste(crop_lg, (170, 0))
comp.paste(crop_np, (340, 0))
comp.paste(crop_no, (510, 0))
comp.paste(crop_ab, (680, 0))

comp.save("scripts/chain_crops_comparison.jpg")
print("Saved scripts/chain_crops_comparison.jpg")
