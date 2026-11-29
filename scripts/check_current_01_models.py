import os
from PIL import Image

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

for i, h in enumerate(covers_28):
    p = os.path.join('assets', 'products', h, 'showcase', '01_model.webp')
    if os.path.exists(p):
        im = Image.open(p)
        print(f"{i+1}. {h}: {im.size}, {os.path.getsize(p)} bytes")
    else:
        print(f"{i+1}. {h}: MISSING")
