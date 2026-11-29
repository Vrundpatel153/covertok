import json
import os
import time
import urllib.request

BASE = "https://covertok.vercel.app"

with open("scripts/28_minimal_prompts.json", "r", encoding="utf-8") as f:
    covers = json.load(f)

keys = ["01_model", "02_angle", "03_quality", "04_feature", "05_marketing"]

# First poll index.html until new cachebuster v=20261125_v33_all28_lifestyle is live
print("Waiting for Vercel deployment of v=20261125_v33_all28_lifestyle...")
for i in range(24):
    try:
        req = urllib.request.Request(f"{BASE}/index.html?t={int(time.time())}", headers={"User-Agent": "Mozilla/5.0"})
        html = urllib.request.urlopen(req, timeout=10).read().decode("utf-8", errors="ignore")
        if "v=20261125_v33_all28_lifestyle" in html:
            print(f"[LIVE] Deployment active after {i*5}s!")
            break
    except Exception as e:
        pass
    time.sleep(5)

passed = 0
mismatches = []
for c in covers:
    h = c["handle"]
    for k in keys:
        local_p = os.path.join("assets", "products", h, "showcase", f"{k}.webp")
        local_sz = os.path.getsize(local_p)
        url = f"{BASE}/assets/products/{h}/showcase/{k}.webp?v=20261125_v33_all28_lifestyle"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = resp.read()
                if resp.status == 200 and len(data) == local_sz:
                    passed += 1
                else:
                    mismatches.append((h, k, resp.status, len(data), local_sz))
        except Exception as e:
            mismatches.append((h, k, "ERR", str(e), local_sz))

print(f"\nLive Vercel showcase byte-parity verified: {passed}/{len(covers)*5}")
if mismatches:
    print("Mismatches:", mismatches)
