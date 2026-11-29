with open('assets/catalog.js', 'r', encoding='utf-8') as f:
    cat = f.read()

import re
start_idx = cat.find('function createProductCard')
end_idx = cat.find('return card;', start_idx)

print(cat[start_idx:end_idx+20])
