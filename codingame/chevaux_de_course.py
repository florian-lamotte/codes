import sys
import math

n = int(input())

inputs = []

temp = 0
ecart = 0

for i in range(n):
    pi = int(input())

    inputs.append(pi)

for i in sorted(inputs):
    if temp == 0 :
        ecart = i - temp
    else:
        if i > temp and (i - temp) < ecart:
            ecart = i - temp

    temp = i

print(ecart)