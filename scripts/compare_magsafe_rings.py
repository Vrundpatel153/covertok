from PIL import Image

black = Image.open('assets/products/magsafe-compatible-transparent-iphone-case-ultra-clear-shockproof-back-cover-with-magnetic-ring/black/01_packshot.webp')
clear_armor = Image.open('assets/products/magsafe-clear-case-for-iphone-13-to-16-series-supports-all-plus-pro-amp-pro-max-models-transparent-shockproof-cover/clear-armor/01_packshot.webp')

comp = Image.new('RGB', (600, 300), (255, 255, 255))
b_t = black.copy()
b_t.thumbnail((280, 280))
c_t = clear_armor.copy()
c_t.thumbnail((280, 280))

comp.paste(b_t, (10, 10))
comp.paste(c_t, (310, 10))
comp.save('C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/magsafe_black_vs_white.jpg')
print("Saved magsafe_black_vs_white.jpg")
