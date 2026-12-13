html = open('scratch/rachel.html', 'r', encoding='utf-8').read()
css = open('scratch/rachel_0.css', 'r', encoding='utf-8').read()

import re

# find main element and its parents
match = re.search(r'<main[^>]*>', html)
if match:
    start = max(0, match.start() - 300)
    end = min(len(html), match.end() + 1000)
    print('\n=== MAIN AND SURROUNDINGS ===\n', html[start:end])

# find page-margin in css
for m in re.finditer(r'\.page-margin\b[^\{]*\{([^}]+)\}', css):
    print('page-margin:', m.group(0))

# find thumbnail-inset-border or hero image
for m in re.finditer(r'<img[^>]*alt="[^"]*thumbnail[^"]*"[^>]*>|<div[^>]*role="img"[^>]*>.*?(?=</div></div></div>)', html, re.DOTALL):
    print('\n=== HERO THUMBNAIL ===\n', m.group(0)[:500])
