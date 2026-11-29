import glob, re

html_files = sorted(glob.glob('*.html'))

removed_count = 0
for f in html_files:
    with open(f, 'r', encoding='utf-8') as fp:
        content = fp.read()
    
    # Pattern to match <li><a ... href="about.html" ...>ABOUT US</a></li>
    # and <li><a ... href="contact.html" ...>CONTACT US</a></li>
    # in mobile drawers
    p1 = r'\s*<li><a\s+[^>]*href=[\'"]about\.html[\'"][^>]*>\s*ABOUT US\s*</a></li>'
    p2 = r'\s*<li><a\s+[^>]*href=[\'"]contact\.html[\'"][^>]*>\s*CONTACT US\s*</a></li>'
    
    new_content, c1 = re.subn(p1, '', content, flags=re.IGNORECASE)
    new_content, c2 = re.subn(p2, '', new_content, flags=re.IGNORECASE)
    
    if c1 > 0 or c2 > 0:
        with open(f, 'w', encoding='utf-8') as fp:
            fp.write(new_content)
        print(f"Cleaned {f}: removed {c1} about links, {c2} contact links")
        removed_count += (c1 + c2)

print(f"Total nav links removed: {removed_count}")
