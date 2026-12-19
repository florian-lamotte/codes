import sys
import math

# light_x: the X position of the light of power
# light_y: the Y position of the light of power
# initial_tx: Thor's starting X position
# initial_ty: Thor's starting Y position
light_x, light_y, initial_tx, initial_ty = [int(i) for i in input().split()]

position_x = initial_tx
position_y = initial_ty

# game loop
while True:
    remaining_turns = int(input())  # The remaining amount of turns Thor can move. Do not remove this line.

    mouvX = ''
    mouvY = ''
    
    if light_x > position_x:
        mouvX = 'E'
        position_x += 1
    elif light_x < position_x:
        mouvX = 'W'
        position_x -= 1

    if light_y > position_y:
        mouvY = 'S'
        position_y += 1
    elif light_y < position_y:
        mouvY = 'N'
        position_y -= 1

    # A single line providing the move to be made: N NE E SE S SW W or NW
    print(mouvY + mouvX)