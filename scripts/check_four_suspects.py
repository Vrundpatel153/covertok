from PIL import Image

suspects = [
    'assets/products/aluminium-frame-transparent-case/cosmic-orange/01_packshot.webp',
    'assets/products/wavy-edge-transparent-shockproof-pastel-cover/pink/01_packshot.webp',
    'assets/products/cute-bear-phone-case-with-plush-keychain-copy-1/sunshine-yellow/01_packshot.webp',
    'assets/products/glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone/neon-blue/01_packshot.webp'
]

sheet = Image.new('RGB', (800, 800), (255, 255, 255))
for i, f in enumerate(suspects):
    im = Image.open(f).convert('RGB')
    im.thumbnail((380, 380))
    col = i % 2
    row = i // 2
    sheet.paste(im, (col * 400 + 10, row * 400 + 10))

out_path = 'C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/four_suspects_test.jpg'
sheet.save(out_path)
print("Saved to", out_path)
