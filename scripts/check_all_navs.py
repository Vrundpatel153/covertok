import glob, re

for f in sorted(glob.glob('*.html')):
    with open(f, encoding='utf-8') as fp:
        content = fp.read()
    
    # Check if desktop nav has about or contact
    m = re.findall(r'<nav[^>]*class="[^"]*main-nav[^"]*"[^>]*>(.*?)</nav>', content, re.DOTALL)
    for nav_content in m:
        if 'about.html' in nav_content or 'contact.html' in nav_content:
            print(f'Desktop nav in {f} has about/contact!')
            
    # Check mobile nav
    m_mob = re.findall(r'<ul[^>]*class="[^"]*mobile-nav-list[^"]*"[^>]*>(.*?)</ul>', content, re.DOTALL)
    for mob_content in m_mob:
        if 'about.html' in mob_content or 'contact.html' in mob_content:
            print(f'Mobile nav in {f} has about/contact!')
