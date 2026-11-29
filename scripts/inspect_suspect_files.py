import os
import glob

suspect_handles = [
    'transparent-magnetic-wireless-charging-phone-case',
    'crystal-studded-luxe-case-orange',
    'ultra-clear-sideless-anti-yellow-back-case',
    'aluminium-frame-transparent-case',
    'wavy-edge-transparent-shockproof-pastel-cover',
    'cute-bear-phone-case-with-plush-keychain-copy-1',
    'glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone',
    'bumper-case'
]

for h in suspect_handles:
    print(f"\n==================== {h} ====================")
    base_dir = os.path.join('assets', 'products', h)
    for root, dirs, files in os.walk(base_dir):
        for f in files:
            if f.endswith(('.webp', '.png', '.jpg', '.jpeg')):
                rel = os.path.relpath(os.path.join(root, f), base_dir)
                size = os.path.getsize(os.path.join(root, f))
                print(f"  {rel} ({size} bytes)")
