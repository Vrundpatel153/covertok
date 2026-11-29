import urllib.request

url = "https://covertok.vercel.app/collections.html"
try:
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=10) as response:
        html = response.read().decode('utf-8')
        if "20261127_v42_single_swatch_fix" in html:
            print("Verified: collections.html has newest cache buster v42!")
        else:
            print("Warning: old version still cached on collections.html")
except Exception as e:
    print("Error:", e)
