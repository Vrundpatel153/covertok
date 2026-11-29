from PIL import Image

sources = [
    ('magsafe_clear_23', 'assets/products/magsafe-clear-case-for-iphone-13-to-16-series-supports-all-plus-pro-amp-pro-max-models-transparent-shockproof-cover/clear-armor/01_packshot.webp'),
    ('magsafe_compatible_26', 'assets/products/magsafe-compatible-transparent-iphone-case-ultra-clear-shockproof-back-cover-with-magnetic-ring/black/01_packshot.webp'),
    ('aluminium_frame_6', 'assets/products/aluminium-frame-transparent-case/cosmic-orange/01_packshot.webp'),
    ('lip_balm_2', 'assets/products/phone-cover-with-built-in-lip-balm-holder-copy-copy-6/raspberry/01_packshot.webp'),
    ('premium_magsafe_25', 'assets/products/premium-magsafe-case-cover-with-metal-camera-ring-shockproof-stylish-with-magnetic-charging-support/black/01_packshot.webp')
]

for name, path in sources:
    im = Image.open(path).convert('RGB')
    w, h = im.size
    # Crop camera cutout (around 0.28w to 0.48w, 0.13h to 0.33h)
    cam = im.crop((int(w*0.28), int(h*0.13), int(w*0.48), int(h*0.33)))
    cam.save(f'scripts/cam_source_{name}.jpg')
    print(f"Saved scripts/cam_source_{name}.jpg")
