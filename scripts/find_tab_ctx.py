with open('frontend/js/app.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if "consultationTab = params.get('tab')" in l:
        print(f"{i+1}: {l.strip()}")
        print(''.join(lines[max(0, i-5):min(len(lines), i+10)]))
