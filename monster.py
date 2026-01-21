from slowprint import *
from player import *
import random as r


#skapar monster klassen med namn, hp, maxhp, strength, goldreward och xpreward

class Monster():
    def __init__(self, name, hp, maxhp, strength, goldreward, xpreward):
        self.name = name
        self.hp = hp
        self.maxhp = maxhp
        self.strength = strength
        self.goldreward = goldreward
        self.xpreward = xpreward

#gör de olika monstrerna från monster klassen 

monster1 = Monster ("Edvin", 0, 5, 5, 10, 5)
monster2 = Monster ("Alvar", 0, 10, 2, 10, 5)
monster3 = Monster ("Wilmer", 0, 5, 3, 15, 5)
monster4 = Monster ("Filip", 0, 10, 3, 15, 10)
monster5 = Monster ("Bengt", 0, 10, 8, 20, 15)

#funktionen som väljer vilket monster man ska möta slumpmässigt 

def vilket_monster():
    x = r.randint(1,100)
    if x <= 25:
        return monster1 
    elif x <= 50:
        return monster2 
    elif x <= 75:
        return monster3 
    
    elif x <= 95:
        return monster4 
    else:
        return monster5 

"""
Funktionen där man möter monstret och där monstrets hp blir satt till spelarens level 
gånger monstrets maxhp och monstrets attack blir spelarens level gånger monstrets styrka.
Man attackerar monstet och gör slumpmässig skada plus spelarens styrka.
När man dödar monstret får man guld och xp beroende på vad monstret har för gold.reward och xp.reward 

"""

def monster(opp):
    
    monster_attack = opp.strength * player.level
    opp.hp = opp.maxhp * player.level
   
    slowprint(f"A monster named {opp.name} appears!")
    slowprint(f"{opp.name} has {opp.hp} hp and does {opp.strength * player.level} damage per attack.")
    
    while opp.hp > 0 and player.hp > 0:
        slowinput("Press enter to attack")

        player_attack = r.randint(1, 6) + player.strength
        opp.hp -= player_attack
        
        slowprint(f"You attack {opp.name} and do {player_attack} damage!")
        slowprint(f"{opp.name} has {opp.hp} hp left.")

        if opp.hp <= 0:
            slowprint(f"You have defeated {opp.name}!")
            player.gold += opp.goldreward
            player.exp += opp.xpreward
            slowprint(f"You got {opp.goldreward} gold and {opp.xpreward} xp!")
            checklvl()
            checkwin()
            break
 
        else:
            player.hp -= monster_attack - player.defence
            slowprint(f"{opp.name} attacks you and does {monster_attack} damage!")
            if player.hp <= 0:
                slowprint("You died")
                player.alive = False
            else:
                slowprint(f"You have {player.hp} hp left.")