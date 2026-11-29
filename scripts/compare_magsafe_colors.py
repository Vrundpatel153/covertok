from PIL import Image

np = Image.open('assets/products/magsafe-compatible-transparent-iphone-case-ultra-clear-shockproof-back-cover-with-magnetic-ring/neon-pink/01_packshot.webp')
no = Image.open('assets/products/magsafe-compatible-transparent-iphone-case-ultra-clear-shockproof-back-cover-with-magnetic-ring/neon-orange/01_packshot.webp')
br = Image.open('assets/products/magsafe-compatible-transparent-iphone-case-ultra-clear-shockproof-back-cover-with-magnetic-ring/brown/01_packshot.webp')

comp = Image.new('RGB', (900, 300), (255, 255, 255))
for i, im in enumerate([np, no, br]):
    t = im.copy()
    t.thumbnail((280, 280))
    comp.paste(t, (i * 300 + 10, 10))

comp.save('C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/magsafe_colors_compare.jpg')
print("Saved magsafe_colors_compare.jpg")
