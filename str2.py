#!/usr/bin/python3
import random

nucleotides = ['A', 'T', 'G', 'C']
length = int(input("Введите длину ДНК: "))

dna_list = [random.choice(nucleotides) for _ in range(length)]
dna = ''.join(dna_list)

print(dna)

