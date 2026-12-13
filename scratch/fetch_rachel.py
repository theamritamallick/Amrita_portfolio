import urllib.request
import re
import json

headers = {'User-Agent': 'Mozilla/5.0'}

req = urllib.request.Request('https://rachelchen.tech/projects/openai', headers=headers)
html = urllib.request.urlopen(req, timeout=10).read().decode('utf-8')

with open('scratch/rachel.html', 'w', encoding='utf-8') as f:
    f.write(html)

css_urls = re.findall(r'href="(/_next/static/css/[^"]+)"', html)
print('CSS URLs:', css_urls)

for idx, u in enumerate(css_urls):
    c_req = urllib.request.Request('https://rachelchen.tech' + u, headers=headers)
    css = urllib.request.urlopen(c_req, timeout=10).read().decode('utf-8')
    with open(f'scratch/rachel_{idx}.css', 'w', encoding='utf-8') as f:
        f.write(css)
    print(f'Wrote scratch/rachel_{idx}.css ({len(css)} bytes)')

print('Done!')
