import glob, os

files = sorted(glob.glob('assets/products/*/showcase/04_feature.webp'))

for idx, f in enumerate(files):
    handle = os.path.basename(os.path.dirname(os.path.dirname(f)))
    print(f"{idx+1:2d}. {handle}")
