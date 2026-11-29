import os
import shutil
import subprocess

src_base = r"C:\Users\vrund\AppData\Local\Google\Chrome\User Data"
dst_base = r"C:\Users\vrund\AppData\Local\Google\Chrome\AutomationData"

os.makedirs(dst_base, exist_ok=True)

# Copy Local State
src_ls = os.path.join(src_base, "Local State")
dst_ls = os.path.join(dst_base, "Local State")
if os.path.exists(src_ls):
    shutil.copy2(src_ls, dst_ls)
    print("Copied Local State")

src_def = os.path.join(src_base, "Default")
dst_def = os.path.join(dst_base, "Default")
os.makedirs(dst_def, exist_ok=True)

# Important session and cookie items to copy
items_to_copy = [
    "Preferences",
    "Secure Preferences",
    "Network",
    "Cookies",
    "Cookies-journal",
    "Login Data",
    "Web Data",
    "Sessions",
    "Storage",
    "IndexedDB",
    "Local Storage"
]

for item in items_to_copy:
    s = os.path.join(src_def, item)
    d = os.path.join(dst_def, item)
    if os.path.exists(s):
        try:
            if os.path.isdir(s):
                if os.path.exists(d):
                    shutil.rmtree(d, ignore_errors=True)
                shutil.copytree(s, d, dirs_exist_ok=True)
            else:
                shutil.copy2(s, d)
            print(f"Copied {item}")
        except Exception as e:
            print(f"Error copying {item}: {e}")

print("Profile sync complete!")
