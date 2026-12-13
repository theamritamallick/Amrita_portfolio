css = open('scratch/rachel_0.css', 'r', encoding='utf-8').read()

import re

for m in re.finditer(r'body[^\{]*\{([^}]+)\}', css):
    print('BODY:', m.group(0))

for m in re.finditer(r'--background:[^;}]+', css):
    print(m.group(0))

for m in re.finditer(r'--foreground:[^;}]+', css):
    print(m.group(0))
