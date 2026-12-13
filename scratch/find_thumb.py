html = open('scratch/rachel.html', 'r', encoding='utf-8').read()

import re

# find thumbnail-inset-border
match = re.search(r'class="[^"]*thumbnail-inset-border[^"]*"[^>]*>(.*?)</div></div>', html, re.DOTALL)
if match:
    print('THUMBNAIL HTML:\n', match.group(0))

# find images in html
for m in re.finditer(r'<img[^>]+>', html):
    print('IMG:', m.group(0))
