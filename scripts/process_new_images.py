import os
from PIL import Image

def fit_to_square(src_path, dest_webp_path, dest_png_path, size=(1024, 1024)):
    im = Image.open(src_path).convert('RGB')
    w, h = im.size
    
    # Target square size
    target_w, target_h = size
    
    # Scale down so it fits nicely inside 1024x1024 with a small margin (e.g. 920 max dim)
    scale = min(940.0 / w, 940.0 / h)
    new_w = int(w * scale)
    new_h = int(h * scale)
    resized = im.resize((new_w, new_h), Image.Resampling.LANCZOS)
    
    # Create pure white background
    bg = Image.new('RGB', (target_w, target_h), (255, 255, 255))
    offset_x = (target_w - new_w) // 2
    offset_y = (target_h - new_h) // 2
    bg.paste(resized, (offset_x, offset_y))
    
    os.makedirs(os.path.dirname(dest_webp_path), exist_ok=True)
    bg.save(dest_webp_path, 'WEBP', quality=92)
    bg.save(dest_png_path, 'PNG')
    print(f"Saved: {dest_webp_path} and {dest_png_path}")

def fit_editorial(src_path, dest_webp_path, dest_png_path, size=(1024, 1024)):
    im = Image.open(src_path).convert('RGB')
    w, h = im.size
    # Center crop or fit
    scale = max(1024.0 / w, 1024.0 / h)
    new_w = int(w * scale)
    new_h = int(h * scale)
    resized = im.resize((new_w, new_h), Image.Resampling.LANCZOS)
    offset_x = (new_w - 1024) // 2
    offset_y = (new_h - 1024) // 2
    cropped = resized.crop((offset_x, offset_y, offset_x + 1024, offset_y + 1024))
    
    os.makedirs(os.path.dirname(dest_webp_path), exist_ok=True)
    cropped.save(dest_webp_path, 'WEBP', quality=92)
    cropped.save(dest_png_path, 'PNG')
    print(f"Saved editorial: {dest_webp_path} and {dest_png_path}")

# 1. Bowknot Black Packshot
fit_to_square(
    r'C:\Users\vrund\.gemini\antigravity\brain\bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba\jet_black_bowknot_pearl_case_1795735680122.jpg',
    'assets/products/premium-bowknot-phone-case-with-detachable-pearl-bracelet/black/01_packshot.webp',
    'assets/products/premium-bowknot-phone-case-with-detachable-pearl-bracelet/black/01_packshot.png'
)

# 2. Plush Bear Black Packshot
fit_to_square(
    r'C:\Users\vrund\.gemini\antigravity\brain\bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba\plush_bear_jet_black_case_packshot_1795735708911.jpg',
    'assets/products/luxury-quilted-crossbody-wallet-phone-case-copy-1/black/01_packshot.webp',
    'assets/products/luxury-quilted-crossbody-wallet-phone-case-copy-1/black/01_packshot.png'
)

# 3. Bowknot Model Showcase
fit_editorial(
    r'C:\Users\vrund\.gemini\antigravity\brain\bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba\cream_bow_pearl_case_editorial_1795735735250.jpg',
    'assets/products/premium-bowknot-phone-case-with-detachable-pearl-bracelet/showcase/01_model.webp',
    'assets/products/premium-bowknot-phone-case-with-detachable-pearl-bracelet/showcase/01_model.png'
)
