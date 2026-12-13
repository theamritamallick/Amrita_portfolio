html = open('scratch/rachel.html', 'r', encoding='utf-8').read()
css = open('scratch/rachel_0.css', 'r', encoding='utf-8').read()

import re

# find grid-12 in css
for m in re.finditer(r'\.grid-12\b[^\{]*\{([^}]+)\}', css):
    print('grid-12:', m.group(0))

# find layout container around grid-12
match = re.search(r'class="[^"]*grid-12[^"]*"', html)
if match:
    start = max(0, match.start() - 400)
    end = min(len(html), match.end() + 1500)
    print('\n=== HTML AROUND GRID-12 ===\n', html[start:end])
