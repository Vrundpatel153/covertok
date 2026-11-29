import glob, os
from PIL import Image

handles = [
    'transparent-magnetic-wireless-charging-phone-case',
    'phone-cover-with-built-in-lip-balm-holder-copy-copy-6',
    'crystal-studded-luxe-case-orange',
    'ultra-clear-sideless-anti-yellow-back-case',
    'premium-leather-finish-slim-case-with-metal-camera-ring',
    'aluminium-frame-transparent-case',
    'wavy-edge-transparent-shockproof-pastel-cover',
    'bumper-case',
    'luxury-crossbody-wallet-phone-case',
    'silver-3d-love-heart-phone-case'
]

# Create a contact sheet of these 10 04_feature images (2x5 grid)
grid = Image.new('RGB', (1254 * 2 // 3, 1254 * 5 // 3), (255, 255, 255))
thumb_w = 1254 // 3
thumb_h = 1254 // 3

contact_sheet = Image.new('RGB', (thumb_w * 5, thumb_h * 2), (245, 245, 245))

for idx, h in enumerate(handles):
    path = f'assets/products/{h}/showcase/04_feature.webp'
    if os.path.exists(path):
        im = Image.open(path).convert('RGB')
        im_thumb = im.resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        col = idx % 5
        row = idx // 5
        contact_sheet.paste(im_thumb, (col * thumb_w, row * thumb_h))

contact_sheet.save(r'C:\Users\vrund\.gemini\antigravity\brain\bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba\contact_sheet_04_feature.jpg', quality=85)
print('Saved contact sheet!')
