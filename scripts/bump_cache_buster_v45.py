import re, glob

old_patterns = [
    r'20261127_v4[0-9]_[a-zA-Z0-9_]*',
    r'20261128_v4[0-9]_[a-zA-Z0-9_]*',
    r'20261127_v4[0-9]',
    r'20261128_v4[0-9]'
]
new_v = '20261128_v45_image_defects_and_swatches_fix'

files = glob.glob('*.html') + glob.glob('assets/*.js') + glob.glob('*.css')

updated_files = 0
for f in files:
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        c = fp.read()
    
    modified = False
    for pat in old_patterns:
        if re.search(pat, c):
            c = re.sub(pat, new_v, c)
            modified = True
            
    if modified:
        with open(f, 'w', encoding='utf-8') as fp:
            fp.write(c)
        updated_files += 1
        print(f"Updated cache busters in {f}")

print(f"Total files updated with cache buster {new_v}: {updated_files}")
