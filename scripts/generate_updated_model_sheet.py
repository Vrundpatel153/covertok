import os
from PIL import Image, ImageDraw, ImageFont

covers_28 = [
    'aluminium-frame-transparent-case',
    'bumper-case',
    'crystal-studded-luxe-case-orange',
    'cute-bear-phone-case-with-plush-keychain-copy-1',
    'glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone',
    'leopard-print-chic-transparent-phone-case',
    'luxury-bow-pearl-chain-phone-case',
    'luxury-crossbody-wallet-phone-case',
    'luxury-quilted-crossbody-wallet-phone-case-copy-1',
    'luxury-quilted-crossbody-wallet-phone-case-copy',
    'luxury-steel-blue-heart-sparkle-phone-case-with-pearl-chain',
    'magsafe-clear-case-for-iphone-13-to-16-series-supports-all-plus-pro-amp-pro-max-models-transparent-shockproof-cover',
    'magsafe-compatible-transparent-iphone-case-ultra-clear-shockproof-back-cover-with-magnetic-ring',
    'pastel-heart-print-soft-silicone-phone-case',
    'phone-cover-with-built-in-lip-balm-holder-copy-copy-6',
    'premium-bowknot-phone-case-with-detachable-pearl-bracelet',
    'premium-leather-finish-slim-case-with-metal-camera-ring',
    'premium-magsafe-case-cover-with-metal-camera-ring-shockproof-stylish-with-magnetic-charging-support',
    'silicone-world-map-travel-phone-case-copy',
    'silver-3d-love-heart-phone-case-copy',
    'silver-3d-love-heart-phone-case',
    'transparent-magnetic-wireless-charging-phone-case',
    'trendy-graphic-phone-cases-copy',
    'ultra-clear-sideless-anti-yellow-back-case',
    'ultra-thin-frosted-phone-cases-copy',
    'untitled-27jul_18-46',
    'vibrant-frame-style-iphone-cases-copy',
    'wavy-edge-transparent-shockproof-pastel-cover'
]

cols = 7
rows = 4
cell_w, cell_h = 300, 340
sheet = Image.new('RGB', (cols * cell_w, rows * cell_h), (255, 255, 255))
draw = ImageDraw.Draw(sheet)
font = ImageFont.load_default()

for i, h in enumerate(covers_28):
    r = i // cols
    c = i % cols
    x = c * cell_w
    y = r * cell_h
    
    p = os.path.join('assets', 'products', h, 'showcase', '01_model.webp')
    if os.path.exists(p):
        im = Image.open(p).convert('RGB')
        im.thumbnail((cell_w - 10, cell_h - 40))
        ox = x + (cell_w - im.width) // 2
        oy = y + 5 + (cell_h - 40 - im.height) // 2
        sheet.paste(im, (ox, oy))
    
    draw.text((x + 8, y + cell_h - 30), f"#{i+1}: {h[:30]}", fill=(0, 0, 0), font=font)
    draw.rectangle([x, y, x + cell_w - 1, y + cell_h - 1], outline=(220, 220, 220))

out_path = 'C:/Users/vrund/.gemini/antigravity/brain/bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba/all_28_model_sheet_updated.jpg'
sheet.save(out_path, quality=90)
print(f"Saved updated model sheet to {out_path}")
