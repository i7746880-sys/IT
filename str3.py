#!/usr/bin/python3

dna = input("Введите последовательность ДНК: ").strip().upper()
valid_nucleotides = ['A', 'T', 'G', 'C']

dna_list = list(dna)

is_valid = True
for base in dna_list:
    if base not in valid_nucleotides:
        is_valid = False
        break

if not is_valid or len(dna_list) == 0:
    print("Ошибка: некорректная последовательность ДНК!")
else:
    print("1) Количество нуклеотидов:")
    for n in valid_nucleotides:
        print(f"   {n}: {dna_list.count(n)}")

    pair_from = ['A', 'T', 'G', 'C']
    pair_to   = ['T', 'A', 'C', 'G']
    
    comp_list = []
    for base in dna_list:
        idx = pair_from.index(base)
        comp_list.append(pair_to[idx])
        
    print("2) Комплементарная цепочка:", ''.join(comp_list))

    # 3) Поиск всех вхождений заданной цепочки
    sub = input("Введите цепочку для поиска: ").strip().upper()
    sub_list = list(sub)
    positions = []

    for i in range(len(dna_list) - len(sub_list) + 1):
        if dna_list[i:i + len(sub_list)] == sub_list:
            positions.append(i)

    print("3) Индексы всех вхождений:", positions)

