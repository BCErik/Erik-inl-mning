from slowprint import *


# skapar spelar klassen med hp machp, defence, level, exp, strength, inventory, guld och om den lever eller inte
class Player():
    def __init__(self, hp, maxhp, defence, level, exp, strength, inventory, gold, alive):
        self.hp = hp
        self.maxhp = maxhp
        self.defence = defence
        self.level = level
        self.exp = exp
        self.strength = strength
        self.inventory = inventory
        self.gold = gold
        self.alive = True

# det spelaren har för stats i början av spelet

player = Player(100, 100, 0, 1, 0, 1, [], 0, True)

# kollar om spelaren lever 
if player.hp <= 0:
    player.alive = False    

# funktion för att kolla om spelaren har tillräckligt med xp för att gå upp i level och om den har det så levlar den upp

def checklvl():   
    xp_req = player.level * 10

    while player.exp >= xp_req:
        player.exp -= xp_req
        player.level += 1
        player.maxhp += 10
        player.hp = player.maxhp
        player.strength += 1

        slowprint(f"LEVEL UP! You are now level {player.level}")
        slowprint(f"New max HP: {player.maxhp}, Strength: {player.strength}")

        xp_krav = player.level * 10

# funktion för att kolla om spelaren har nått level 15 och vunnit spelet

def checkwin():
    if player.level >= 15:
        slowprint("Congratulations! You have reached level 15")
        player.alive = False

# funktion för att printa ut spelarens stats

def stats():
    slowprint("Your stats are:")
    print(f"""
    Level: {player.level}
    XP: {player.exp}/{player.level * 10}
    HP: {player.hp}/{player.maxhp}
    Strength: {player.strength}
    Defence: {player.defence}
    Gold: {player.gold}
    """)