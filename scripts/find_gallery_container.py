with open('product.html', 'r', encoding='utf-8') as f:
    pdp = f.read()

import re
matches = re.findall(r'<div[^>]*class="[^"]*(?:thumb|gallery|rail)[^"]*"[^>]*>', pdp, re.I)
for m in matches:
    print(m)

# Also check pdp_controller.js for gallery render function
with open('assets/pdp_controller.js', 'r', encoding='utf-8') as f:
    ctrl = f.read()

for m in re.finditer(r'renderGallery|renderThumbnails', ctrl):
    idx = m.start()
    print(ctrl[idx:idx+300])
