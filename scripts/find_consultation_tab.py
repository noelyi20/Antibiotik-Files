with open('frontend/js/app.js', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = [m.start() for m in re.finditer(r"consultationTab", text)]
for idx in matches:
    print(text[max(0, idx-40):min(len(text), idx+100)])
    print('---')
