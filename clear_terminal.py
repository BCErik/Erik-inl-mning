import os 

# funktionen för att rensa terminalen 

def clear_terminal():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")