from PIL import Image

files_to_check = [
    'assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.webp',
    'assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/02_packshot_bare.webp',
    'assets/products/crystal-studded-luxe-case-orange/cosmic-orange/01_packshot.webp',
    'assets/products/crystal-studded-luxe-case-orange/cosmic-orange/02_packshot_bare.webp',
    'assets/products/ultra-clear-sideless-anti-yellow-back-case/crystal-clear/01_packshot.webp',
    'assets/products/ultra-clear-sideless-anti-yellow-back-case/crystal-clear/02_packshot_bare.webp',
]

sheet = Image.new('RGB', (600, 900), (240, 240, 240))
for i, f in enumerate(files_to_check):
    im = Image.open(f).convert('RGB')
    im.thumbnail((280, 280))
    col = i % 2
    row = i // 2
    sheet.paste(im, (col * 300 + 10, row * 300 + 10))

out_path = 'C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/bare_vs_packshot_test.jpg'
sheet.save(out_path)
print("Saved to", out_path)
