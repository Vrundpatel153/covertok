import urllib.request
import time

urls = [
    'https://covertok.vercel.app/assets/products/crystal-studded-luxe-case-orange/cosmic-orange/01_packshot.webp?v=20261124_v28_phone_fitted_and_models',
    'https://covertok.vercel.app/assets/products/ultra-clear-sideless-anti-yellow-back-case/crystal-clear/01_packshot.webp?v=20261124_v28_phone_fitted_and_models',
    'https://covertok.vercel.app/assets/products/glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone/neon-blue/01_packshot.webp?v=20261124_v28_phone_fitted_and_models',
    'https://covertok.vercel.app/assets/products/glow-edge-glow-in-dark-transparent-shockproof-clear-cover-with-bumper-camera-protection-for-iphone/neon-orange/01_packshot.webp?v=20261124_v28_phone_fitted_and_models',
    'https://covertok.vercel.app/assets/products/magsafe-compatible-transparent-iphone-case-ultra-clear-shockproof-back-cover-with-magnetic-ring/white/01_packshot.webp?v=20261124_v28_phone_fitted_and_models',
    'https://covertok.vercel.app/assets/products/bumper-case/black/01_packshot.webp?v=20261124_v28_phone_fitted_and_models',
    'https://covertok.vercel.app/assets/products/bumper-case/dark-blue/01_packshot.webp?v=20261124_v28_phone_fitted_and_models',
    'https://covertok.vercel.app/assets/products/crystal-studded-luxe-case-orange/showcase/01_model.webp?v=20261124_v28_phone_fitted_and_models',
    'https://covertok.vercel.app/assets/products/premium-leather-finish-slim-case-with-metal-camera-ring/showcase/01_model.webp?v=20261124_v28_phone_fitted_and_models',
    'https://covertok.vercel.app/assets/products/transparent-magnetic-wireless-charging-phone-case/showcase/01_model.webp?v=20261124_v28_phone_fitted_and_models'
]

print("Auditing live Vercel deployment...")
for u in urls:
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = resp.read()
            print(f"[{resp.status}] Length: {len(data)} bytes - {u.split('/')[-3]}/{u.split('/')[-2]}/{u.split('/')[-1]}")
    except Exception as e:
        print(f"[FAIL] {e} - {u}")
