import sys
import math

l = int(input())
h = int(input())
t = input()

lettres = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', '?']

for _ in range(h):
    row = input()

    chaine = ''

    for i in t:
        if i.upper() in lettres:
            position = lettres.index(i.upper()) * l
        else:
            position = lettres.index('?') * l
        
        chaine = chaine + row[position:position + l]
    
    print(chaine)