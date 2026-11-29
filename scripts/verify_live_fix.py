import urllib.request
import json
import time

urls = [
    'https://covertok.vercel.app/assets/products_data.js?v=20261127_v41_swatch_fix',
    'https://covertok.vercel.app/assets/catalog.js?v=20261127_v41_swatch_fix',
    'https://covertok.vercel.app/assets/pdp_controller.js?v=20261127_v41_swatch_fix',
    'https://covertok.vercel.app/assets/products/premium-bowknot-phone-case-with-detachable-pearl-bracelet/black/01_packshot.webp?v=20261127_v41_swatch_fix',
    'https://covertok.vercel.app/assets/products/luxury-quilted-crossbody-wallet-phone-case-copy-1/black/01_packshot.webp?v=20261127_v41_swatch_fix'
]

print("Polling Vercel deployment status...\n")

for attempt in range(12):
    all_ok = True
    for u in urls:
        req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
        try:
            with urllib.request.urlopen(req, timeout=8) as resp:
                code = resp.getcode()
                if code != 200:
                    all_ok = False
                    print(f"[{attempt+1}] {u} -> HTTP {code}")
        except Exception as e:
            all_ok = False
            print(f"[{attempt+1}] {u} -> error: {e}")
            break
            
    if all_ok:
        print("\nAll live assets confirmed 200 OK on Vercel!")
        break
    time.sleep(5)
