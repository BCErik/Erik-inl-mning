class Weapons:
    
    def __init__(self, name, damage, price):
        self.name = name 
        self.damage = damage
        self.price = price

class WeaponTable:
    # skapar olika vapen med väldigt fina slutvapen 
    dagger = Weapons("Dagger", 3, 25)
    bow = Weapons("Bow", 4, 40)
    sword = Weapons("Sword", 5, 50)
    spear = Weapons("Spear", 5, 55)
    mace = Weapons("Mace", 6, 60)
    axe = Weapons("Axe", 7, 75)
    slipper = Weapons("Slipper", 9999997, 998)
    rubber_ducky = Weapons("Rubber Ducky", 9999998, 999)
    nerf_gun = Weapons("Nerf Gun", 9999999, 1000)

    all_weapons = [dagger, bow, sword, spear, mace, axe, slipper, rubber_ducky, nerf_gun]