import json, base64

with open(r'C:\Users\vrund\.gemini\antigravity\brain\bf9d02b0-6d62-46dd-8569-a82dd4dbb8ba\.system_generated\steps\63510\output.txt', 'r', encoding='utf-8') as f:
    text = f.read()

start = text.find('data:image/')
if start != -1:
    end = text.find('"', start)
    if end == -1: end = len(text)
    data_url = text[start:end]
    header, b64 = data_url.split(',', 1)
    img_data = base64.b64decode(b64)
    with open('scripts/chatgpt_black_bowknot_case.jpg', 'wb') as out:
        out.write(img_data)
    print('Saved scripts/chatgpt_black_bowknot_case.jpg successfully! Size:', len(img_data))
else:
    print('data:image/ not found')
