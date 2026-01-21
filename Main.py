from player import *   # importerar spelarens klass och funktionerna stats och checklvl
from monster import * # importerar monster klassen och alla monster
from Weapon import * # importerar vapen klassen och alla vapen
from armor import * # importerar armor klassen och alla rustningar/kläder

import random as r   # importerar random funktionen 
from slowprint import slowprint, slowinput  # importerar slowprint och slowinput funktionerna 
from clear_terminal import clear_terminal # importerar clear_terminal funktionen 
from merchant import merchant # importerar merchant funktionen
from trapmodule import trap # importerar trap funktionen
from Item import * # importerar bag funktionen


"""
Funktionen där det väljs vad som ska hända. Om man ska möta ett monster, 
om man ska möta handelsmannen eller om man ska råka hamna i en fälla. 
"""

def door ():
    case = r.randint(1,21)
    if case <= 17:
        monster(vilket_monster())
    elif case <= 19:
        merchant()
    else:
        trap()

""" 
funktionen för att säga om man kan välja på att öppna en av 1, 2 eller 3 dörrar,
 och sedan göra att man går in i den, och sedan så kör man dörr funktionen. Valen gör 
 ingenting men det kändes som att det är bra att ha ett val när man går igenom dörrarna
 så man kan känna att man har kontrol över det man gör. Men det har man inte
"""
def main_door():
    number_of_door = r.randint(1,4)

    if number_of_door == 1:
        slowinput("You can only go through one door. You go through it. Press enter to continue.")
        door ()
    elif number_of_door == 2:
        slowinput("You can go through 2 doors, do you want to go through door 1 or door 2?")
        door()
    else:
        slowinput("You can go through three doors, do you want to go through door 1, 2 or 3?")
        door()


# Main funktionen där spelet körs och startar 

def main():
    
    while player.alive or player.hp > 0:
        slowprint("What do you want to do?")
        val = input(""" 
                1. Open a door   2. Check statss
                3. Open backpack  4. Clear terminal
                q. quit game
                """)
   
        if val == "1":
            main_door()
        elif val == "2":
            stats()
        elif val == "3":
            bag()
        elif val == "4":
            clear_terminal()
        elif val == "q":
            break
        else:
            print("You must choose one of the options in the menu")
            continue

slowprint("Hello. Welcome to The Dungeon Of DOOM")
main()

if player.hp <= 0:
    slowprint("Game Over.")
    slowprint (f"You reached level {player.level}")
else:
    slowprint("You win")