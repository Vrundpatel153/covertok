import os, glob
from PIL import Image, ImageDraw, ImageFont

files = sorted(glob.glob('assets/products/*/showcase/04_feature.webp'))

font = ImageFont.truetype(r'C:\Windows\Fonts\segoeui.ttf', 16)
font_bold = ImageFont.truetype(r'C:\Windows\Fonts\segoeuib.ttf', 18)

thumb_size = 350
caption_h = 70
card_w = thumb_size
card_h = thumb_size + caption_h

# 4 sheets, 7 items per sheet (1 row of 7)
for sheet_idx in range(4):
    start = sheet_idx * 7
    end = min(start + 7, len(files))
    items = files[start:end]
    
    sheet = Image.new('RGB', (card_w * len(items), card_h), (240, 240, 240))
    draw = ImageDraw.Draw(sheet)
    
    for i, f in enumerate(items):
        handle = os.path.basename(os.path.dirname(os.path.dirname(f)))
        im = Image.open(f).convert('RGB')
        thumb = im.resize((thumb_size, thumb_size), Image.Resampling.LANCZOS)
        
        x = i * card_w
        sheet.paste(thumb, (x, 0))
        
        # Draw caption
        draw.rectangle([x, thumb_size, x + card_w, card_h], fill=(255, 255, 255), outline=(220, 220, 220))
        draw.text((x + 10, thumb_size + 10), f"#{start + i + 1}", font=font_bold, fill=(245, 130, 32))
        
        # Word wrap handle
        parts = handle.split('-')
        line1 = '-'.join(parts[:len(parts)//2])
        line2 = '-'.join(parts[len(parts)//2:])
        draw.text((x + 45, thumb_size + 10), line1[:25], font=font, fill=(30, 30, 30))
        draw.text((x + 45, thumb_size + 35), line2[:25], font=font, fill=(30, 30, 30))
        
    out_path = rf'C:\Users\vrund\.gemini\antigravity\brain\bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba\sheet_{sheet_idx + 1}.jpg'
    sheet.save(out_path, quality=85)
    print(f"Saved sheet_{sheet_idx + 1}.jpg")
