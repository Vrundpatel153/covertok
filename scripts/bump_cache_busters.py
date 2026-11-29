import os, re

old_cb = "20261128_v46_all_defects_and_swatches_fixed_image_defects_and_swatches_fix"
new_cb = "20261129_v47_full_1_1_bleed_no_space"

updated_files = []

for root, dirs, files in os.walk('.'):
    # Skip git, brain, node_modules
    if any(x in root for x in ['.git', '.gemini', 'node_modules', 'scripts/test_out']):
        continue
    for f in files:
        if f.endswith(('.html', '.js', '.css')):
            p = os.path.join(root, f)
            try:
                with open(p, 'r', encoding='utf-8') as file:
                    content = file.read()
                if old_cb in content:
                    new_content = content.replace(old_cb, new_cb)
                    with open(p, 'w', encoding='utf-8') as file:
                        file.write(new_content)
                    updated_files.append(p)
            except Exception as e:
                pass

print(f"Updated cache buster in {len(updated_files)} files to {new_cb}.")
