import json

with open('scripts/active_pillarbox_issues.json', 'r', encoding='utf-8') as f:
    issues = json.load(f)

photo_issues = []
packshot_issues = []

for item in issues:
    t = item.get('type')
    p = item.get('path')
    prod = item.get('product')
    top_edge = item.get('top_edge', 255)
    bot_edge = item.get('bot_edge', 255)
    left = item.get('left', 0)
    right = item.get('right', 0)
    top = item.get('top', 0)
    bot = item.get('bot', 0)
    
    # A photo has non-white content reaching an edge while other edges are white bars
    # Or in crystal-beaded-phone-charm where left and right are white (70-200px) and top/bot are < 20px
    is_photo = False
    if top_edge < 245 or bot_edge < 245:
        is_photo = True
    elif t == 'LETTERBOX':
        is_photo = True
    elif (left > 40 and right > 40) and (top < 15 or bot < 15):
        is_photo = True
        
    if is_photo:
        photo_issues.append(item)
    else:
        packshot_issues.append(item)

print(f"Total issues: {len(issues)}")
print(f"Photographic pillarbox/letterbox issues: {len(photo_issues)}")
print(f"Isolated packshot issues: {len(packshot_issues)}")

print("\n--- PHOTOGRAPHIC ISSUES ---")
for x in photo_issues:
    print(f"[{x['type']}] {x['product']}: {x['path']} (L={x['left']} R={x['right']} T={x['top']} B={x['bot']})")

with open('scripts/photo_issues.json', 'w', encoding='utf-8') as f:
    json.dump(photo_issues, f, indent=2)
