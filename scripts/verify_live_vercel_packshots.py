import urllib.request, time

BASE = "https://covertok.vercel.app"
urls = [
    f"{BASE}/assets/products_data.js?v=20261123_phone_fitted",
    f"{BASE}/assets/pdp_controller.js?v=20261123_phone_fitted",
    f"{BASE}/assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/01_packshot.webp",
    f"{BASE}/assets/products/transparent-magnetic-wireless-charging-phone-case/cosmic-orange/02_packshot_bare.webp",
    f"{BASE}/assets/products/transparent-magnetic-wireless-charging-phone-case/dark-blue/01_packshot.webp",
    f"{BASE}/assets/products/crystal-studded-luxe-case-orange/cosmic-orange/01_packshot.webp",
    f"{BASE}/assets/products/crystal-studded-luxe-case-orange/cosmic-orange/02_packshot_bare.webp",
    f"{BASE}/assets/products/ultra-clear-sideless-anti-yellow-back-case/crystal-clear/01_packshot.webp",
    f"{BASE}/assets/products/ultra-clear-sideless-anti-yellow-back-case/crystal-clear/02_packshot_bare.webp",
    f"{BASE}/assets/products/bumper-case/black/01_packshot.webp",
    f"{BASE}/assets/products/bumper-case/black/02_packshot_bare.webp",
    f"{BASE}/assets/products/luxury-steel-blue-heart-sparkle-phone-case-with-pearl-chain/steel-blue/01_packshot.webp",
    f"{BASE}/assets/products/silver-3d-love-heart-phone-case-copy/espresso-brown/01_packshot.webp",
]

print("Verifying live Vercel assets...")
success_count = 0
for u in urls:
    for attempt in range(5):
        try:
            req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=10) as resp:
                code = resp.status
                length = len(resp.read())
                print(f"[HTTP {code}] ({length} bytes) -> {u}")
                success_count += 1
                break
        except Exception as e:
            if attempt < 4:
                time.sleep(3)
            else:
                print(f"[FAIL] {u}: {e}")

print(f"\nLive verification passed: {success_count}/{len(urls)}")
