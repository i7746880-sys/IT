#!/usr/bin/python3
import sys

lines = [line.rstrip('\n') for line in sys.stdin]
lines.sort(reverse=True)

for line in lines:
    print(line)

