import os
import glob

old_tag = "20261127_v41_swatch_fix"
new_tag = "20261127_v42_single_swatch_fix"

files_to_check = glob.glob("*.html") + glob.glob("assets/*.js")
modified_files = []

for file_path in files_to_check:
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    if old_tag in content:
        new_content = content.replace(old_tag, new_tag)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(new_content)
        modified_files.append(file_path)

print(f"Bumped cache buster from '{old_tag}' to '{new_tag}' in {len(modified_files)} files:")
for m in modified_files:
    print(f" - {m}")
