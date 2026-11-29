import requests
import time

BASE_URL = "https://covertok.vercel.app"
CACHE_BUSTER = "v=20261127_v40_packshot_fix"

print(f"Testing live production deployment at {BASE_URL}...")

# 1. Check index.html
resp = requests.get(f"{BASE_URL}/?cb={int(time.time())}", timeout=15)
print(f"GET / -> Status {resp.status_code}")
has_cb = CACHE_BUSTER in resp.text
print(f"Has cache buster '{CACHE_BUSTER}': {has_cb}")

# 2. Check updated image assets directly on Vercel
images_to_check = [
    "/assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.webp",
    "/assets/products/transparent-magnetic-wireless-charging-phone-case/dark-blue/01_packshot.webp",
    "/assets/products/transparent-magnetic-wireless-charging-phone-case/showcase/04_feature.webp",
    "/assets/products/transparent-magnetic-wireless-charging-phone-case/showcase/05_marketing.webp",
    "/assets/products/aluminium-frame-transparent-case/cosmic-orange/01_packshot.webp"
]

for img in images_to_check:
    url = f"{BASE_URL}{img}?cb={int(time.time())}"
    r = requests.get(url, timeout=15)
    print(f"GET {img} -> Status {r.status_code}, {len(r.content)} bytes, Content-Type: {r.headers.get('Content-Type')}")

print("Verification complete.")
