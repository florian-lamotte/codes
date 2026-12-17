import sys
import math

n = int(input())  # the number of temperatures to analyse

temp = 0

for i in input().split():
    # t: a temperature expressed as an integer ranging from -273 to 5526
    t = int(i)

    if temp == 0:
        temp = t

    if abs(t) <= abs(temp):
        if abs(t) == abs(temp) and t < temp:
            temp = abs(t)
        else:
            temp = t

print(temp)