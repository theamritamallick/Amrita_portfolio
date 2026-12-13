html = open('scratch/rachel.html', 'r', encoding='utf-8').read()

import re
# Let's find the main article layout, header, toc
print('=== TITLE & HEADER ===')
for m in re.finditer(r'<h1[^>]*>.*?</h1>', html, re.DOTALL):
    print('H1:', m.group(0))

for m in re.finditer(r'<h2[^>]*>.*?</h2>', html, re.DOTALL):
    print('H2:', m.group(0))

# Let's inspect the entire DOM structure around TOC and main content
print('\n=== NAV / BREADCRUMB ===')
for m in re.finditer(r'<nav[^>]*>.*?</nav>', html, re.DOTALL):
    print('NAV:', m.group(0)[:600])

# Let's print the first 4000 characters inside <main>
m_main = re.search(r'<main[^>]*>(.*?)</main>', html, re.DOTALL)
if m_main:
    print('\n=== MAIN CONTENT (FIRST 3000 chars) ===')
    print(m_main.group(1)[:3000])
else:
    print('No <main> tag found')
