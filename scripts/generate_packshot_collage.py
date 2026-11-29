import os, json
from PIL import Image, ImageDraw, ImageFont

manifest = json.load(open('scripts/28_minimal_prompts.json'))

thumb_w, thumb_h = 240, 240
cols = 4
rows = 7

collage = Image.new('RGB', (cols * thumb_w, rows * thumb_h), (245, 245, 245))
draw = ImageDraw.Draw(collage)

for idx, p in enumerate(manifest):
    ps_path = p['packshot']
    # Check if webp or png exists
    if not os.path.exists(ps_path):
        ps_path = ps_path.replace('.png', '.webp')
        
    c = idx % cols
    r = idx // cols
    x = c * thumb_w
    y = r * thumb_h
    
    if os.path.exists(ps_path):
        try:
            with Image.open(ps_path) as im:
                im_rgb = im.convert('RGB')
                im_thumb = im_rgb.resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
                collage.paste(im_thumb, (x, y))
        except Exception as e:
            draw.text((x + 10, y + 100), f'Error: {e}', fill=(255, 0, 0))
    else:
        draw.text((x + 10, y + 100), 'Missing', fill=(255, 0, 0))
        
    # Draw label box
    draw.rectangle([x, y, x + thumb_w, y + 26], fill=(0, 0, 0))
    draw.text((x + 5, y + 5), f'[{idx+1:02d}] {p["handle"][:24]}', fill=(255, 255, 255))

out_path = 'scripts/packshots_audit_grid.jpg'
collage.save(out_path, quality=90)
print(f'Collage saved to {out_path}')
