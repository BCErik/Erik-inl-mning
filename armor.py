# skapar armor klassen med namn defence och pris 

class Armor():
    def __init__(self, name, defence, price):
        self.name = name
        self.defence = defence
        self.price = price


# skapar alla olika rustningar i en klass så man kan exportera/imortera dem lättare
class ArmorTable:

    
    socks = Armor("Socks", 1, 15)
    hoodie = Armor("Hoodie", 1, 20)
    gloves = Armor("Gloves", 1, 20)
    shoes = Armor("Shoes", 1, 25)
    pants = Armor("Pants", 2, 40)
    coat = Armor("Jacket", 3, 60)
    helmet = Armor("Helmet", 2, 50)
    ring = Armor("lord of the rings ring", 100, 1000)

# lägger in alla armour i en lista för att kunna printa ut de lättare

    all_armour = [hoodie, socks, shoes, pants, coat, helmet, gloves, ring]