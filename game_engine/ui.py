"""Terminal helpers: ANSI colours, typewriter printing, banner decorators, intro text."""


import time as t

RED = "\033[91m"
BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
MAGENTA = "\033[95m"
CYAN = "\033[36m"
PURPLE = "\033[35m"
BOLD = "\033[1m"
RESET = "\033[0m"

def tw(text, delay=0.02):
    for char in text:
        print(char, end="", flush=True)
        t.sleep(delay)
    print()
def fast_tw(text, delay=0.01):
    for char in text:
        print(char, end="", flush=True)
        t.sleep(delay)
    print()
def slow_tw(text, delay=0.12):
    for char in text:
        print(char, end="", flush=True)
        t.sleep(delay)
    print()

# decorative decorators
def asterisks(text):
    def wrapper(*args,**kwargs):
        print("\n ******************************* \n")
        text(*args,**kwargs)
        print("\n ******************************* \n")
    return wrapper

#launch messages.
tilda="\n ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ \n"

def intro():
    print(tilda)
    tw("The Dealer: Welcome to the Blackjack 2.0 table.")
    tw("The goal is to get your hand's total value as close to 21 without going over.")
    input("\nPress Enter to continue.\n")
    tw("This is a single-deck game. Each round, we will each start with two cards. My second card remains hidden until you stay your hand.\nDuring your turn you can 'hit' (draw cards) or use items, until you are ready to stay (end turn).")
    input("\nPress Enter to continue.\n")  
    tw("Aces are worth 11, or 1 if that would put one of us over 21.\nPer casino rules, I will always hit on a 'soft' 17 (if I have an Ace), but stay on a hard 17 (no Ace) or higher.")
    input("\nPress Enter to continue.\n")
    tw("This casino is not like others you may have visited. You may use any and all tools at your disposal, including card-counting. \nSuch play is encouraged, actually. I find it to be more... 'satiating.'\n")
