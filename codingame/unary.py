import sys
import math

message = input()
message = [str(ord(i)) for i in message]

binaire = []
conversion = []
temp = None

for i in message:
    binaire.append(bin(int(i))[2:])

binaire = ''.join(binaire)

for i in binaire:
    if i != temp:
        if int(i) == 1:
            conversion.append(' 0 ')
        elif int(i) == 0:
            conversion.append(' 00 ')
        
        temp = i
    
    conversion.append('0')

print(''.join(conversion).strip())