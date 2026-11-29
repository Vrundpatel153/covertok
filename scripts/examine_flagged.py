import json
import os
from PIL import Image
import numpy as np

with open('assets/products_data.js', 'r', encoding='utf-8') as f:
    text = f.read()

prefix = 'window.CovertokProducts = window.PRODUCTS_DATA = '
raw_json = text[len(prefix):].rstrip().rstrip(';')
products = json.loads(raw_json)

flagged_handles = [
    'premium-bowknot-phone-case-with-detachable-pearl-bracelet',
    'luxury-quilted-crossbody-wallet-phone-case-copy-1',
    'wavy-edge-transparent-shockproof-pastel-cover',
    'silicone-suction-phone-grip-pad',
    'magsafe-compatible-transparent-iphone-case-ultra-clear-shockproof-back-cover-with-magnetic-ring',
    'premium-silicone-watch-bands-available-in-18-colors-copy-1',
    'premium-tempered-glass-screen-protector-with-easy-installation-kit',
    'premium-magnetic-leather-loop-straps-for-apple-watch',
    'premium-magsafe-case-cover-with-metal-camera-ring-shockproof-stylish-with-magnetic-charging-support',
    'foldable-magnetic-phone-holder-strong-magnet-suction-mount-for-desk-wall-car-dashboard-windshield-360-adjustable-rotation-vacuum-adsorption-stand',
    'luxury-steel-blue-heart-sparkle-phone-case-with-pearl-chain',
    'cute-bear-phone-case-with-plush-keychain'
]

for p in products:
    handle = p.get('handle', '')
    if handle in flagged_handles or any(h in handle for h in flagged_handles):
        print(f"\n=======================================================")
        print(f"Handle: {handle}")
        print(f"Title: {p.get('title')}")
        print(f"Primary image: {p.get('primary_image')}")
        print(f"Colors ({len(p.get('colors', []))}):")
        for i, c in enumerate(p.get('colors', [])):
            print(f"  [{i}] name='{c.get('name')}', hex='{c.get('hex')}', img='{c.get('image')}'")
