import time

# Funktionen slowprint skriver ut texten långsamt med en fördröjning mellan varje tecken

def slowprint(text, end="\n", delay=0.05):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print(end,end="")


#skriver ut genom slowprint och gör om den till en input och returnar svaret.
def slowinput(text):
   
    slowprint(text, end="")
    return input("")