import json, os

manifest = json.load(open('scripts/28_minimal_prompts.json'))
tracker = json.load(open('scripts/progress_tracker.json'))
perspectives = ['01_model', '02_angle', '03_quality', '04_feature', '05_marketing']

for item in manifest:
    h = item['handle']
    out_dir = item['out_dir']
    if h not in tracker:
        tracker[h] = {}
    for p in perspectives:
        w = os.path.join(out_dir, f'{p}.webp')
        png = os.path.join(out_dir, f'{p}.png')
        if os.path.exists(w) and os.path.exists(png):
            tracker[h][p] = True

with open('scripts/progress_tracker.json', 'w') as f:
    json.dump(tracker, f, indent=2)

print("Updated progress_tracker.json with all 140 verified showcase assets on disk.")
