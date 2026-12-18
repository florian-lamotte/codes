import sys
import math

# game loop
while True:
    temp = 0
    indice = 0

    for i in range(8):
        mountain_h = int(input())  # represents the height of one mountain.
        
        if mountain_h > temp:
            temp = mountain_h
            indice = i

    # The index of the mountain to fire on.
    print(indice)