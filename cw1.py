#!/usr/bin/python3

x, y = map(int, input().split())
if x * y == 0:
    print('Axes')
else:
    if x > 0:
        if y > 0:
            print('I')
        else:
            print('IV')
    else:
        if y > 0:
            print('II')
        else:
            print('III')

