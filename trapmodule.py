from slowprint import *  
from player import *
import random as r 


# bestämmer vilken fälla spelaren hamnar i och om den ska göra 20, 25 eller 30 skada och kollar sedan om man dog

def trap():
    case = r.randint(1,4)  
    if case == 1:
        slowprint("You stepped on an arrow trap! You lose 20 hp")
        player.hp -= 20
        slowprint(f"You have {player.hp} hp left")
        if player.hp <= 0:
            player.alive = False
            slowprint("You died")
    elif case == 2:
        slowprint("You stepped on a poison trap! You lose 25 hp")
        player.hp -= 25
        slowprint(f"You have {player.hp} hp left")
        if player.hp <= 0:
            player.alive = False
            slowprint("You died")
    elif case == 3:
        slowprint("You stepped on a pit trap! You lose 30 hp")
        player.hp -= 30
        slowprint(f"You have {player.hp} hp left")
        if player.hp <= 0:
            player.alive = False
            slowprint("You died")
