import sys, os, base64
from PIL import Image

def process_image(b64_data_file, out_webp, out_png):
    with open(b64_data_file, "r") as f:
        b64_str = f.read().strip()
        
    if "," in b64_str:
        b64_str = b64_str.split(",")[1]
        
    raw_bytes = base64.b64decode(b64_str)
    temp_file = out_png + ".tmp"
    with open(temp_file, "wb") as f:
        f.write(raw_bytes)
        
    with Image.open(temp_file) as im:
        w, h = im.size
        if w != h:
            min_dim = min(w, h)
            left = (w - min_dim) // 2
            top = (h - min_dim) // 2
            im = im.crop((left, top, left + min_dim, top + min_dim))
            
        im_resized = im.convert("RGB").resize((1254, 1254), Image.Resampling.LANCZOS)
        im_resized.save(out_png, "PNG")
        im_resized.save(out_webp, "WEBP", quality=92)
        
    if os.path.exists(temp_file):
        os.remove(temp_file)
        
    print(f"Saved: {out_webp} ({os.path.getsize(out_webp)} bytes) and {out_png}")

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python save_square_image.py <b64_file> <out_webp> <out_png>")
        sys.exit(1)
    process_image(sys.argv[1], sys.argv[2], sys.argv[3])
