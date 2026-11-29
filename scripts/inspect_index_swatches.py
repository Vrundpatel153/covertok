with open('index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

import re
matches = [m.start() for m in re.finditer(r'Bowknot', idx, re.I)]
for m in matches:
    print("=== BOWKNOT MATCH IN index.html ===")
    print(idx[max(0, m-300):min(len(idx), m+600)])
