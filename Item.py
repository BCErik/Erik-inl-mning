from player import *
from slowprint import *
from armor import *
from Weapon import *

# funktionen där man printar ut vad som finns i ens inventorys

def bag():
    if not player.inventory:
        slowprint("Your inventory is empty.")
    else:
        slowprint("Your inventory contains:")
        for item in player.inventory:
            slowprint(f"- {item.name}: (Price: {item.price} gold)")