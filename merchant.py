from slowprint import slowprint, slowinput
from armor import *
from Weapon import *
from player import player



"""
Funktionen som hanterar handelsmannen där spelaren kan köpa vapen och rustningar
Man printar ut mängden guld spelaren har, och sedan får man välja om man vill köpa rustning eller vapen
Sedan printas alla vapen eller rustningar ut med deras pris och stats och man får välja vad man vill köpa
Om man har tillräcklig med guld så köper man det man valde och man tar sedan bort hur mycket guld det 
kostade från spelaren och lägger till vapnet/rustningen i spelarens inventory och lägger till statsen från
det köpta föremålet till spelarens stats.
Om man inte har råd så kommer man tillbaka till startsidan av handelsmannen
"""
def merchant(): 
    slowprint("You stumble upon a merchant!")
    while True:
        slowprint(f"\nYou have {player.gold} gold.")
        choice = slowinput("""
    What do you want to buy?
    1. Weapons
    2. Armor
    q. Leave shop
     """)
        if choice == "1":
            slowprint("You chose to buy Weapons.")
            slowprint("Weapons:")
            for i in range(len(WeaponTable.all_weapons)):
                weapon = WeaponTable.all_weapons[i]
                slowprint(f"{i + 1}. {weapon.name} - {weapon.price} gold - Strength: {weapon.damage}")
            
            buy_choice = slowinput("Enter the number of the weapon you want to buy or q to go back: ")
            if buy_choice == "q":
                continue
            elif buy_choice.isdigit() and 1 <= int(buy_choice) <= len(WeaponTable.all_weapons):
                selected_weapon = WeaponTable.all_weapons[int(buy_choice) - 1]
                if player.gold >= selected_weapon.price:
                    player.gold -= selected_weapon.price
                    player.strength += selected_weapon.damage
                    player.inventory.append(selected_weapon)
                    WeaponTable.all_weapons.remove(selected_weapon)
                    slowprint(f"You bought the {selected_weapon.name}!")
                    slowprint(f"Your strength increased by {selected_weapon.damage}!")
                else:
                    slowprint("You don't have enough gold.")
            else:
                slowprint("Invalid input.")
        elif choice == "2":
            slowprint("You chose to buy Armor.")
            slowprint("Armor:")
            for i in range(len(ArmorTable.all_armour)):
                armor = ArmorTable.all_armour[i]
                slowprint(f"{i + 1}. {armor.name} - {armor.price} gold - Defence: {armor.defence}")    
            buy_choice = slowinput("Enter the number of the armor you want to buy or q to go back: ")
            if buy_choice == "q":
                break
            elif buy_choice.isdigit() and 1 <= int(buy_choice) <= len(ArmorTable.all_armour):
                selected_armor = ArmorTable.all_armour[int(buy_choice) - 1]
                if player.gold >= selected_armor.price:
                    player.gold -= selected_armor.price
                    player.defence += selected_armor.defence
                    player.inventory.append(selected_armor)
                    ArmorTable.all_armour.remove(selected_armor)
                    slowprint(f"You bought the {selected_armor.name}!")
                    slowprint(f"Your defence increased by {selected_armor.defence}!")
                else:
                    slowprint("You don't have enough gold.")
        elif choice == "q":
            slowprint("You leave the shop.")
            break
        else:
            slowprint("Choose a valid option.")
