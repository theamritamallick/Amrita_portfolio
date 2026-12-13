css = open('scratch/rachel_0.css', 'r', encoding='utf-8').read()

import re

selectors = [
    r'\.project-title\b',
    r'\.project-section-label\b',
    r'\.project-meta-label\b',
    r'\.project-meta-value\b',
    r'\.project-content-text\b',
    r'\.project-content-media\b',
    r'\.project-content-grid\b',
    r'\.project-measure\b',
    r'\.tap-target\b',
    r'\.thumbnail-inset-border\b',
    r'nav\.relative\b',
]

for s in selectors:
    print('=== SELECTOR:', s, '===')
    for m in re.finditer(s + r'[^\{]*\{([^}]+)\}', css):
        print(m.group(0))

# Also search for layout classes
print('\n=== ASIDE / SIDEBAR CSS ===')
for m in re.finditer(r'aside[^\{]*\{([^}]+)\}', css):
    print(m.group(0))

# Search for the grid layout in HTML
html = open('scratch/rachel.html', 'r', encoding='utf-8').read()
# Let's find where the sidebar and main meet
match = re.search(r'(<div[^>]*class="[^"]*grid[^"]*"[^>]*>.*?<aside.*?</div>)', html, re.DOTALL)
if match:
    print('\n=== GRID PARENT ===')
    print(match.group(1)[:1000])
else:
    # Look for <aside
    for m in re.finditer(r'<aside[^>]*>', html):
        start = max(0, m.start() - 300)
        end = min(len(html), m.end() + 300)
        print('\n=== ASIDE CONTEXT ===')
        print(html[start:end])
