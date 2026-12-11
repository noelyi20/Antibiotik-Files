import glob

files = glob.glob('frontend/**/*.js', recursive=True) + glob.glob('frontend/**/*.html', recursive=True)
total_em_dashes = 0
for filepath in files:
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    cnt = content.count('\u2014')
    if cnt > 0:
        print(f"Em-dashes in {filepath}: {cnt}")
        total_em_dashes += cnt

print(f"Total em-dashes found across frontend: {total_em_dashes}")
