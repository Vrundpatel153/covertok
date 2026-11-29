from bs4 import BeautifulSoup

soup = BeautifulSoup(open("index.html", "r", encoding="utf-8").read(), "html.parser")
links = soup.find_all("a", href=lambda h: h and "product.html" in h)

sections = {}
for a in links:
    parent_section = a.find_parent("section") or a.find_parent("div", class_=lambda c: c and "section" in c)
    sec_id = parent_section.get("id") or parent_section.get("class") if parent_section else "no_section"
    sec_key = str(sec_id)
    sections[sec_key] = sections.get(sec_key, 0) + 1

print("Product links distribution in index.html:")
for k, v in sections.items():
    print(f"  {k}: {v} links")
