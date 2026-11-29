from PIL import Image

p23 = 'assets/products/magsafe-clear-case-for-iphone-13-to-16-series-supports-all-plus-pro-amp-pro-max-models-transparent-shockproof-cover/clear-armor/01_packshot.webp'
p26 = 'assets/products/magsafe-compatible-transparent-iphone-case-ultra-clear-shockproof-back-cover-with-magnetic-ring/black/01_packshot.webp'

im23 = Image.open(p23)
im26 = Image.open(p26)

im23.save('scripts/magsafe_clear_23.jpg')
im26.save('scripts/magsafe_compatible_26.jpg')
print("Saved scripts/magsafe_clear_23.jpg and scripts/magsafe_compatible_26.jpg")
