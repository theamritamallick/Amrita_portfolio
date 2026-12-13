import re

html = open('scratch/rachel.html', 'r', encoding='utf-8').read()
css = open('scratch/rachel_0.css', 'r', encoding='utf-8').read()

print('=== FONTS IN CSS ===')
for m in re.finditer(r'@font-face\s*\{([^}]+)\}', css):
    print(m.group(0))

print('\n=== FONT FAMILIES ===')
for f in set(re.findall(r'font-family:\s*([^;}]+)', css)):
    print(f.strip())

# Look for Overview link
for m in re.finditer(r'href="[^"]*overview"', html, re.IGNORECASE):
    start = max(0, m.start() - 600)
    end = min(len(html), m.end() + 600)
    print('TOC Context:\n', html[start:end])
    print('='*50)
    break

# Look for Hero image
for m in re.finditer(r'OpenAI x Hardware', html):
    start = max(0, m.start() - 400)
    end = min(len(html), m.end() + 400)
    print('Hero / text context:\n', html[start:end])
    print('='*50)
    break

# Search for colors in CSS variables
print('\n=== CSS VARIABLES / ROOT ===')
for m in re.finditer(r':root\s*\{([^}]+)\}', css):
    print(m.group(0))
