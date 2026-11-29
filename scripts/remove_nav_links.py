import os, re

html_files = [
    'index.html', 'product.html', 'collections.html', 'combo.html',
    'about.html', 'contact.html', 'privacy-policy.html', 'refund-policy.html',
    'shipping-policy.html', 'terms-of-service.html', 'search.html',
    'snippets/header.html'
]

pattern = re.compile(
    r'\s*<li class="nav-item">\s*<a [^>]*href="about\.html"[^>]*>.*?</a>\s*</li>\s*<li class="nav-item">\s*<a [^>]*href="contact\.html"[^>]*>.*?</a>\s*</li>',
    re.IGNORECASE | re.DOTALL
)

for fpath in html_files:
    if not os.path.exists(fpath):
        continue
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()

    new_content, count = pattern.subn('', content)
    if count > 0:
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Removed About/Contact from navbar in {fpath} ({count} match)")
    else:
        # Try alternate pattern if formatted differently
        alt_pattern = re.compile(
            r'\s*<li\s+class="nav-item">\s*<a\s+class="nav-link[^"]*"\s+href="about\.html">ABOUT US</a>\s*</li>\s*<li\s+class="nav-item">\s*<a\s+class="nav-link[^"]*"\s+href="contact\.html">CONTACT US</a>\s*</li>',
            re.IGNORECASE | re.DOTALL
        )
        new_content, count2 = alt_pattern.subn('', content)
        if count2 > 0:
            with open(fpath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Removed About/Contact (alt) from navbar in {fpath} ({count2} match)")
        else:
            print(f"No match in {fpath}")
