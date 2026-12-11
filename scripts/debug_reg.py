with open('frontend/index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if "userAuthTab === 'register'" in line:
        print(f'Start line: {i+1}')
        for j in range(i, min(len(lines), i+150)):
            print(f'{j+1}: {lines[j]}', end='')
            if 'Masuk ke Akun Anda' in lines[j]:
                if j+1 < len(lines): print(f'{j+2}: {lines[j+1]}', end='')
                if j+2 < len(lines): print(f'{j+3}: {lines[j+2]}', end='')
                break
        break
