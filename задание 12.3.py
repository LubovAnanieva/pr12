ru_en = {}
with open('en-ru.txt', 'r', encoding= 'utf-8') as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        en_part, ru_part = line.split(' - ')
        for ru in ru_part.split(', '):
            if ru not in ru_en:
                ru_en[ru] = [en_part]
            else:
                ru_en[ru].append(en_part)

with open('ru-en.txt', 'w', encoding='utf-8') as f:
    for ru in sorted(ru_en.keys()):
        eng = ', '.join(sorted(ru_en[ru]))
        f.write(f"{ru} – {eng}\n")