"""Every shop item (ITEM class, effect functions, and the master item list)."""

import random as R
from game_engine import state
from game_engine.ui import BLUE, GREEN, RED, RESET, YELLOW, asterisks, fast_tw, slow_tw, tw
from game_engine.cards import (
    EnergyCard, GHOSTCARD, Holo, Joker, RockCard, dealer, player, redeck, search,
)
from game_engine.betting import balprint, betset


# item functions
class ITEM:
    sold=False
    def __init__(self,name,itemdesc,effect,value):
        self.name=name
        self.itemdesc=itemdesc
        self.effect=effect
        self.value=value

    def __str__(self):
        return self.name

    def desc(self):
        return self.itemdesc

    def use(self):
        if self.effect is not None:
            success = self.effect()
            if success:
                state.inventory.remove(self)
        else:
            print("This item has no usable effect.")

    def sell(self,pricemult):
        while True:
            if state.keyflag==False:
                tw(f"Are you sure you want to sell this item? You will receive ${self.value*pricemult}.  (Y/N)")
                sel=input("> ").strip().lower()
                if sel not in ("y", "yes", "n", "no"):
                    print("Invalid input. Please enter Y or N.")
                    continue
                elif sel in ("y", "yes", ""):
                    state.bal+=self.value*pricemult
                    if self in state.inventory:
                        state.inventory.remove(self)
                        tw(f"\nYou have sold your {self.name} for ${self.value}. Your balance is now {state.bal}")
                    return
                elif sel in ("n", "no"):
                    return
            else:
                state.bal+=self.value*pricemult
                if self in state.inventory:
                    state.inventory.remove(self)
                    print(f"\nYou have sold your {self.name} for ${self.value}.")
                    return


def BON(mult):
    state.BONmult=mult
    state.BONflag=True

# items
def HoC():
    
    hearts = [card for card in state.deck if card.suit == "Hearts"]
    
    if not hearts:
        print("Activation failed. There are no Heart cards in the deck right now.")
        return False
    
    rank_order = {
        "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7,
        "8": 8, "9": 9, "10": 10,
        "Jack": 11, "Queen": 12, "King": 13, "Ace": 14
    }
    
    target = max(hearts, key=lambda c: rank_order[c.rank])
    
    asterisks(tw)('"Heart of the Cards, guide me!" you shout.')
    state.deck.remove(target)
    state.deck.insert(0, target)
    tw(f"The {target} has been placed on top of the deck.")
    return True
HeartOfCards = ITEM("Heart of the Cards", f"The highest {RED}Heart{RESET} card currently in the deck will be moved to the top of the deck.", HoC, 20)

def DiR():
    
    diamonds = [card for card in state.deck if card.suit == "Diamonds"]
    
    if not diamonds:
        print("Activation failed. There are no Diamond cards in the deck right now.")
        return False
    
    rank_order = {
        "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7,
        "8": 8, "9": 9, "10": 10,
        "Jack": 11, "Queen": 12, "King": 13, "Ace": 14
    }
    
    target = max(diamonds, key=lambda c: rank_order[c.rank])
    
    asterisks(tw)("You find a Diamond in the Rough.")
    state.deck.remove(target)
    state.deck.insert(0, target)
    tw(f"The {target} has been placed on top of the deck.")
    return True
DiamondInRough = ITEM("Diamond in the Rough", f"The highest {RED}Diamond{RESET} card currently in the deck will be moved to the top of the deck.", DiR, 20)

def GC():
    target = None
    for card in reversed(player.hand):
        if card.suit == "Clubs":
            target = card
            break
    if target is None:
        print("Activation failed. You aren't holding any Club cards.")
        return False
    asterisks(tw)("You activate your Golf Club. Now watch this drive.")
    target.discard(player.hand)                                                             ######## FIX
    print(f"You have sent the {target} back to the discard pile.")
    tw("Nice shot.")
    tw(f"You now have the {player} in your hand.")
    return True
GolfClub = ITEM("Golf Club", f"Send your last-drawn {BLUE}Club{RESET} card to the discard pile.", GC, 5)

def PoN():

    if len(state.deck)>2:
        asterisks(tw)("You activate... Pot of Need! It allows you to choose one card from the deck! From near the top of the deck, that is! Specifically, one of the first three cards! Of the deck!")
        target1=state.deck[0]
        target2=state.deck[1]
        target3=state.deck[2]
        while True:
            tw(f"Your options are: \n1. {target1}, \n2. {target2}, \n3. {target3}.")
            tw("Make your choice, duelist-- I mean, player.")
            cchoice= input("> ").strip()

            if cchoice not in ("1", "2", "3"):
                print("Invalid input. Please enter 1, 2, or 3.")
            if cchoice=="1":
                target=target1
                player.hand.append(target1)
                state.deck.remove(target1)
            elif cchoice=="2":
                target=target2
                player.hand.append(target2)
                state.deck.remove(target2)
            elif cchoice=="3":
                target=target3
                player.hand.append(target3)
                state.deck.remove(target3)
            tw(f"You have added {target} to your hand.")
            R.shuffle(state.deck)
            return True
    else:
        print("Activation failed. There are not enough cards in the deck.")
        return False
PotOfNeed = ITEM("Pot of Need", "Look at the top three cards of the deck. Draw one of them, then shuffle the other two back into the deck.",PoN, 10 )

def PoG():
    asterisks(tw)("You activate... Pot of Grievance!")
    tw("Look, just don't file a complaint. We can work something out.")
    state.deck.append(dealer.hand[0])
    dealer.hand.pop(0)
    R.shuffle(state.deck)
    dealer.hand.insert(0,state.deck[0])
    tw(f"The Dealer's new visible card is the {state.deck[0]}. His hidden card remains the same.")
    state.deck.pop(0)
    tw("Happy?")
    return True
PotOfGrievance = ITEM("Pot of Grievance", "Shuffle the Dealer's first card back into the deck, then have him draw a new one.", PoG, 20)

def PoP():
    asterisks(tw)("You activate... Pot of Piety!")
    tw("Scared, player?")
    player.draw()
    state.bet=0
    tw("\nYour current bet is now zero dollars.")
    return True
PotOfPiety = ITEM("Pot of Piety", "Draw one card, then set your bet to 0 for this hand.", PoP, 5)

def EoE():
    if state.eoeflag==False:
        asterisks(tw)("You activate the Eye of Eons.")
        tw(f"The Dealer's hidden card is revealed. It is the {dealer.hand[1]}.")
        tw("\nI know I heavily implied cheating was allowed, but...")
        state.eoeflag=True
        return True
    else:
        tw("Activation failed. You have already activated the Eye of Eons this round.")
        return False
EyeOfEons = ITEM("Eye of Eons", "Reveal the Dealer's hidden card.", EoE, 5)

def PoE():
    choiceflag=False
    asterisks(tw)("You insert the last piece of the Puzzle of Eons. You sense a presence within.")
    while True:
        tw("Enter any card value from 1-11. You will draw a card of that value. Remember that Aces are worth 1 and/or 11.")
        cchoice=input("> ").strip()
        if cchoice not in ("1", "2", "3","4","5","6","7","8","9","10","11"):
            print("Invalid input. Please enter a number between 1 and 11.")
            continue
        elif cchoice in ("1", "11"):
            for card in state.deck:
                if card.rank == "Ace":
                    target=card
                    player.hand.append(target)
                    state.deck.remove(target)
                    choiceflag=True
                    break
            if choiceflag==False:
                R.shuffle(state.Gy)
                for card in state.Gy:
                    if card.rank == "Ace":
                        target=card
                        player.hand.append(target)
                        state.Gy.remove(target)
                        choiceflag=True
                        break
        elif cchoice in ("2", "3","4","5","6","7","8","9","10"):
            for card in state.deck:
                if card.value==int(cchoice):
                    target=card
                    player.hand.append(target)
                    state.deck.remove(target)
                    choiceflag=True
                    break
            if choiceflag==False:
                R.shuffle(state.Gy)
                for card in state.Gy:
                    if card.value==int(cchoice):
                        target=card
                        player.hand.append(target)
                        state.Gy.remove(target)
                        choiceflag=True
                        break
        if choiceflag:
            print(f"You draw the {target.name}")
            return True
        else:
            print("No card of that value could be found.")
            return False
PuzzleOfEons=ITEM("Puzzle of Eons","Draw a random card of any value you choose.",PoE,25)

def NoE():
    if len(state.deck)==0:
        redeck()
    if len(state.deck)>4:
        asterisks(tw)("You activate the Necklace of Eons. You can see up to five cards into the future.")
        tw(f"The next five cards in the deck are the {state.deck[0]}, the {state.deck[1]}, the {state.deck[2]}, the {state.deck[3]}, and the {state.deck[4]}.")
    elif len(state.deck)==4:
        asterisks(tw)("You activate the Necklace of Eons. You can see four cards in the future.")
        tw(f"The remaining four cards in the deck are the {state.deck[0]}, the {state.deck[1]}, the {state.deck[2]}, and the {state.deck[3]}.")
    elif len(state.deck)==3:
        asterisks(tw)("You activate the Necklace of Eons. You can see three cards in the future.")
        tw(f"The remaining three cards in the deck are the {state.deck[0]}, the {state.deck[1]}, and the {state.deck[2]}")
    elif len(state.deck)==2:
        asterisks(tw)("You activate the Necklace of Eons. You can see two cards in the future.")
        tw(f"The remaining two cards in the deck are the {state.deck[0]} and the {state.deck[1]}.")
    elif len(state.deck)==1:
        asterisks(tw)("You activate the Necklace of Eons. You can see one card in the future.")
        tw(f"The last remaining card in the deck is the {state.deck[0]}.")
    return True
NecklaceOfEons=ITEM("Necklace of Eons","View the next five cards in the deck, once.",NoE,20)

def RingE():
    if state.ringflag == True:
        tw("You are already wearing the Ring of Eons.")
        return False
    else:
        asterisks(tw)("You put the Ring of Eons on your finger.")
        state.ringflag=True
        tw("Nice ring. Does it come in mens' sizes?")
        return True
def ringcheck():
    if state.ringflag==True:
        if player.score+state.deck[0].value==21:
            asterisks(fast_tw)("Your Ring of Eons glows with ancient energy-- fortune awaits.\nDepleted of magic, the ring fades into nothing.")
            state.ringflag=False
            return True
        else:
            print("\nYou are wearing the Ring of Eons. The next time drawing a card would give you 21, you will be notified.")
    else: return False
RingOfEons=ITEM("Ring of Eons","After activating: the next time drawing would bring your hand value to 21, you are alerted, once.", RingE,10)

def SoE():
    number = sum(player.hand)
    suit = max(player.hand, key=lambda c: c.value).suit
    rank = str(number) if number<12 else "Ghost"
    fusion = GHOSTCARD(f"{number} of {suit}",number,rank,suit)     # create a GHOSTCARD with value of total hand score             # REVERT TO ORIGINAL EFFECT
    player.clearhand()
    player.hand.append(fusion)
    asterisks(tw)(f"You activate the Scale of Eons. Your cards have fused into the {fusion}.")
    return True
ScaleOfEons=ITEM("Scale of Eons","Fuse your cards together into one, with a value that equals the sum of its materials.",SoE,5)

def KoE():
    if state.shopOpen==False:
        asterisks(tw)(f"You turn the Key of Eons. Your items have been sold, and the Item Shop has been {GREEN}re-opened.{RESET}")
        state.keyflag=True
        for item in state.inventory:
            if not item == KeyOfEons:
                item.sell(1)
        state.keyflag=False
        balprint()
        state.shopOpen=True
        return True
    else:
        while True:
            print("\nThe Item Shop is already open. Are you sure you want to use the Key of Eons? (Y/N): ")
            sel = input("> ").strip().lower()
            if sel not in ("y", "yes", "n", "no"):
                print("Invalid input. Please enter Y or N.")
                continue
            elif sel in ("y", "yes",""):
                asterisks(tw)("You turn the Key of Eons. Your items disappear, and the Item Shop is still open.")
                state.keyflag=True
                for item in state.inventory:
                    item.sell(1)              # sell item at 1 times value
                state.keyflag=False
                state.shopOpen = True
                return True
            elif sel in ("n", "no"):
                print("\nYou decide not to use the Key of Eons. The Item Shop remains open.")
                return False
KeyOfEons=ITEM("Key of Eons","Sell all your items at their full value, then re-open the shop.",KoE,0)

def Shield():
    if state.shieldflag==True:
        asterisks(tw)("You hold up the Shield of Eons, bracing yourself...")
        state.shieldflag=False
        return True
    else:
        print("Activation failed. You already have a Shield of Eons active.")
        return False
def shieldcheck():   # in round()
    if state.shieldflag==True:
        print("You are wielding the Shield of Eons. The next time you lose a round, you will lose no money.")
def shieldact():     # in lose()
    if state.shieldflag==True:
        print("Your Shield of Eons shields your chips from the Dealer's greedy hands-- and shatters.")
        state.bet=0
        state.shieldflag=False
        return
ShieldOfEons=ITEM("Shield of Eons","The next time you lose a hand, you lose no money.",Shield,10)

def LS():
    if state.sharkflag==False:
        asterisks(tw)("You call up your local loan shark.")
        slow_tw('The Loan Shark: "Yeah, I can front you some action..."')
        state.sharkmoney = 2*state.max_bet
        state.sharkflag=True
        state.bal += state.sharkmoney
        asterisks(tw)(f"The Loan Shark lends you ${state.sharkmoney}. You have 5 rounds until he collects.")
        return True
    else:
        print("Activation failed. You've already borrowed from the Loan Shark-- don't get in over your head.")
        return False
def loansharkcheck():
    if state.sharkflag==True:
        state.sharkcnt+=1
        if state.sharkcnt==4:
            tw('\nThe Loan Shark calls you. "You got one more round til I come get my money.')
        elif state.sharkcnt==5:
            asterisks(tw)('\nThe Loan Shark appears with his guys. "Uhhhh, you forgetting something?')
            state.bal -= state.sharkmoney
            state.sharkflag=False
            tw(f"\nThe Loan Shark's guys shake you down for ${state.sharkmoney}. You now have ${state.bal}.")
LoanShark=ITEM("Loan Shark","Receive money equal to double the current maximum bet. You have to pay it back in 5 rounds.",LS,0)

investment=ITEM("401k","Buy for half the current maximum bet value, sell later for half the maximum bet value.",None,int(state.max_bet/2) )

def SR():
    if len(state.deck)>0:
        asterisks(tw)(f"You shave the {state.deck[0]} off the top of the deck.")
        state.deck[0].discard(state.deck)
    else:
        redeck()
        asterisks(tw)(f"You shave the {state.deck[0]} off the top of the deck.")
        state.deck[0].discard(state.deck)
    return True
ShavingRazor=ITEM("Shaving Razor","Discard one card from the top of the deck.",SR,5)

def GB():
    if len(state.inventory)==3:
        state.inventory.append(R.choice(itemlist))
    elif len(state.inventory)==2:
        for _ in range(2):
            state.inventory.append(R.choice(itemlist))
    elif len(state.inventory)==1:
        for _ in range(3):
            state.inventory.append(R.choice(itemlist))
    asterisks(tw)(f"You open the Gift Bag. Your inventory now consists of: {state.inventory[0]}, {state.inventory[1]}, and {state.inventory[2]}")
    return True
GiftBag=ITEM("Gift Bag","Fill your inventory with random items.",GB,15)

def MM():
    if len(player.hand)==2:
        asterisks(tw)("WHAM! You activate the Mulligan Mallet.")
        player.clearhand()
        for _ in range(2):
            player.draw()
        tw("\nYou have discarded your old hand and received two new cards.")
        return True
    else:
        print("Activation failed. You can only use this item while holding two cards.")
        return False
MulliganMallet=ITEM("Mulligan Mallet","Discard your hand and redraw. Only usable when you have two cards.",MM,5)

def SE():
    target=search("2")
    if target!=None:
        asterisks(tw)("You activate your Snake Eye.")
        player.hand.append(target)
        target.discard(state.deck)
        print(f"You have added the {target} to your deck.")
        return True
    else:
        print("Activation failed. There are no 2's currently in the deck.")
        return False
SnakeEye = ITEM("Snake Eye", "Draw a 2 from the deck.", SE, 5)

def WM():
    if state.wolfflag == True:
        print("You are already wearing a Wolf Medallion.")
        return False
    else:
        asterisks(tw)("You put the Wolf Medallion around your neck.")
        state.wolfflag=True
        return True
def wolfcheck():
    if state.wolfflag==True:
        if player.score+state.deck[0].value>21:
            asterisks(print)("\nYour Wolf Medallion hums-- danger is near.\nThe medallion loses its magical potency, and you toss it.")
            state.wolfflag=False
            return True
        else:
            print("\nYou are wearing the Wolf Medallion. The next time drawing a card would cause you to bust, you will be notified.")
    else: return False
WolfMedallion=ITEM("Wolf Medallion","After activating: the next time that drawing would cause you to bust out, you are alerted, once.",WM,10)

def CoB():
    card1 = search("Hearts") or search("Diamonds")
    if not card1:
        print("Activation failed. There are not enough red cards in the deck.")
        return False
    card1.discard(state.deck)
    card2 = search("Hearts") or search("Diamonds")
    if not card2:
        state.deck.append(card1)  # put the first card back, it was removed to keep it from coming up again in search()
        print("Activation failed. There are not enough red cards in the deck.")
        return False
    
    player.hand.append(card1)
    player.hand.append(card2)
    card2.discard(state.deck)
    
    asterisks(tw)("You hesitantly take a sip from the Cup of Blood. Turns out it's not actually blood, but a dry red wine.")
    tw(f"\nYou draw the {card1} and the {card2}.")
    tw(f"Your hand now consists of the {player.hand}.")
    
    drawn_cards = [card1, card2]
    tw("\nChoose a card to discard:")
    for i, card in enumerate(drawn_cards, 1):
        print(f"{i}. {card}")
    
    while True:
        tw("Enter choice or card name:")
        sel = input("> ").strip()
        if sel.isdigit():
            index = int(sel) - 1
            if 0 <= index < len(drawn_cards):
                drawn_cards[index].discard(drawn_cards)
                break
            else:
                print("Invalid number. Try again.")
        else:
            found = False
            for card in drawn_cards:
                if str(card).lower() == sel.lower() or getattr(card, "name", "").lower() == sel.lower():
                    card.discard(drawn_cards)
                    found = True
                    break
            if found:
                break
            else:
                print("Card not found. You must choose one of the two cards you drew from Cup of Blood's effect.")    
    return True
CupOfBlood = ITEM("Cup of Blood",f"Draw two {RED}red{RESET} cards from the deck, then discard one of them.",CoB,10)

def CoI():
    card1 = search("Spades") or search("Clubs")
    if not card1:
        print("Activation failed. There are not enough black cards in the deck.")
        return False
    card1.discard(state.deck)
    card2 = search("Spades") or search("Clubs")
    if not card2:
        state.deck.append(card1)  # put the first card back, it was removed to keep it from coming up again in search()
        print("Activation failed. There are not enough black cards in the deck.")
        return False
    
    player.hand.append(card1)
    player.hand.append(card2)
    card2.discard(state.deck)
    
    asterisks(tw)("You hesitantly take a sip from the Cup of Ink, trying not to barf.")
    tw(f"\nYou draw the {card1} and the {card2}.")
    tw(f"Your hand now consists of the {player.hand}.")
    
    drawn_cards = [card1, card2]
    tw("\nChoose a card to discard:")
    for i, card in enumerate(drawn_cards, 1):
        print(f"{i}. {card}")
    
    while True:
        tw("Enter choice or card name:")
        sel = input("> ").strip()
        if sel.isdigit():
            index = int(sel) - 1
            if 0 <= index < len(drawn_cards):
                drawn_cards[index].discard(drawn_cards)
                break
            else:
                print("Invalid number. Try again.")
        else:
            found = False
            for card in drawn_cards:
                if str(card).lower() == sel.lower() or getattr(card, "name", "").lower() == sel.lower():
                    card.discard(drawn_cards)
                    found = True
                    break
            if found:
                break
            else:
                print("Card not found. You must choose one of the two cards you drew from Cup of Ink's effect.")    
    return True
CupOfInk=ITEM("Cup of Ink", f"Draw two {BLUE}black{RESET} cards from the deck, then discard one.", CoI, 10)

def MH():
    asterisks(tw)("You activate Mystical Hats.")
    print(f"Your cards are: {player}")
    ptarget = R.choice(player.hand)
    dtarget = R.choice(dealer.hand)
    player.hand.append(dtarget)
    dealer.hand.remove(dtarget)
    dealer.hand.append(ptarget)
    player.hand.remove(ptarget)

    tw(f"You have swapped your {ptarget} with the Dealer's {dtarget}.")
    return True
MagicalHat=ITEM("Mystical Hats","Swap a random card of yours with a random one of the Dealer's.",MH,10)

def CM():
    if dealer.hand[0].rank=="King":
        asterisks(tw)("You activate Check-Mate. Your opponent's King is toast.")
        dealer.hand[0].discard(dealer.hand)
        dealer.hand.insert(0,state.deck[0])
        del state.deck[0]
        return True
    else:
        print("Activation failed. Your opponent's first card is not a King.")
        return False
Checkmate=ITEM("Checkmate","If the Dealer's first card is a King, destroy it, then replace it with a card from the deck.",CM,5)

def GF():
    asterisks(tw)("You activate Go-Fish.")
    tw('The Dealer: "No, this is the BLACKJACK table, not the-- oh, whatever."')
    print("\nGuess the value of the Dealer's second card:")
    
    if len(dealer.hand) < 2:
        print("Activation failed. The Dealer must have at least two cards to play Go Fish.")
        return False

    while True:
        inp = input("> ").strip().lower()
        if inp in ("ace", "a"):
            guess = 11          # or 1, depending on how your Card.value works
        elif inp.isdigit() and 2 <= int(inp) <= 11:
            guess = int(inp)
        else:
            print("Invalid guess. You must guess a number between 2 and 11 (or 'ace'/'a').")
            continue
        if guess == dealer.hand[1].value:
            tw(f"\n{YELLOW}Correct!{RESET}")
            tw(" ! Gift Bag added to inventory !")
            state.inventory.append(GiftBag)
            tw(" ! 401k added to inventory !")
            state.inventory.append(investment)
            return True
        else:
            tw("\nGo Fish.")
            player.draw()
            return True
GoFish=ITEM("Go-Fish","Guess the value of the Dealer's second card. If you are correct, you will receive a big reward. If not, draw a card.",GF,20)

def GBf():
    asterisks(tw)("You activate Ground Beef.")
    state.bal += state.bet
    betset()
    return True
GroundBeef=ITEM("Ground Beef","Place a new bet to raise or lower the 'steaks.'",GBf,5)

def Sh():
    spades = [card for card in state.deck if card.suit=="Spades"]
    if not spades:
        print(f"Activation failed. There are no more {BLUE}Spade{RESET} cards in the deck")
        return False
    else:
        dig = R.choice(spades)
        player.hand.append(dig)
        tw(f"You have drawn the {dig}.")
        return True
Shovel=ITEM("Shovel",f"Draw a random {BLUE}Spade{RESET} card.",Sh,10)

def GoldSh():
    spades = [card for card in state.deck if card.suit == "Spades"]
    if not spades:
        print(f"Activation failed. There are no {BLUE}Spade{RESET} cards in the deck.")
        return False
    choices = spades[:5]
    tw("Choose a card from the list:")
    for i, card in enumerate(choices, 1):
        print(f"{i}. {card}")
    while True:
        inp = input("> ").strip()
        if not inp.isdigit():
            print("Invalid selection. Enter a number.")
            continue
        sel = int(inp)
        if 1 <= sel <= len(choices):
            choice = choices[sel - 1]
            state.deck.remove(choice)
            player.hand.append(choice)
            tw(f"You have added {choice} to your hand.")
            return True
        else:
            print(f"Please choose a number between 1 and {len(choices)}.")
GoldenShovel=ITEM("Golden Shovel",f"View up to 5 {BLUE}Spade{RESET} cards from the deck, choose one of them to add to your hand.",GoldSh,15)

def GP():
    if len(dealer.hand)<2:
        print("Activation failed. The Dealer must have at least two cards to play Go-Pher.")
        return False
    else:
        asterisks(tw)("You activate Go-pher.")
        tw('The Dealer: "Just making stuff up now."')
        print("\nGuess the suit of the Dealer's second card:  (S/H/C/D)")
        guess = input("> ").strip().lower()
        while True:
            if guess in ["s","spades","spade","h","hearts","heart","c","clubs","club","d","diamonds","diamond"]:
                tw(f"\n{YELLOW}Correct!{RESET}")
                tw(" ! Ground Beef added to inventory !")
                state.inventory.append(GroundBeef)
                tw(" ! Shovel added to inventory !")
                state.inventory.append(Shovel)
                tw(" ! Rock added to inventory !")
                state.inventory.append(Rock)
                return True
            else:
                print("Invalid guess. Please enter a suit name or initial. (Spades/Hearts/Clubs/Diamonds)")
                continue
GoPher=ITEM("Go-pher","Guess the suit of the Dealer's second card. If you are correct, you will receive a reward. If not, draw a card.",GP,15)

def Joke():
    asterisks(tw)("You activate Jimbo.")
    tw("\nA meddlesome Joker has been shuffled into the deck. Whoever draws it wins that round.")
    state.deck.append(Joker)
    R.shuffle(state.deck)
    state.jimboflag=True
    return True
Jimbo=ITEM("Jimbo",f"Shuffle a {Joker} into the deck. Whoever draws it wins that round.\n*Joker cards have no score value and no suit.",Joke,10)

def BPack():
    asterisks(tw)("You open your Booster Pack.")
    tw("\nA rare Holo Card has been shuffled into the deck. If you draw it, you'll gain a lot of money.")
    state.deck.append(Holo)
    R.shuffle(state.deck)
    state.holoflag=True
    return True
BoosterPack=ITEM("Booster Pack",f"Shuffle a {Holo} into the deck. If you draw it, you get money equal to the maximum bet.\n*Holo cards have no score value and no suit.",BPack,5)

def Rck():
    asterisks(tw)("You somehow shove a rock into the deck.")
    tw('The Dealer looks completely dumbfounded.')
    state.deck.append(RockCard)
    R.shuffle(state.deck)
    return True
Rock=ITEM("Rock","Shuffle a rock into the deck. Whoever draws it cannot draw again for the rest of the round.\n*Rocks have no score value and no suit.",Rck,5)

def NRG():
    asterisks(tw)("You play your Energy Card.")
    player.hand.append(EnergyCard)
    tw("You have added an Energy Card to your hand.")
    return True
Energy=ITEM("Energy Card","Add an Energy Card to your hand. It has a score value of 1.",NRG,5)


# master list to populate shop:
itemlist=[Rock,BoosterPack,Jimbo,GoldenShovel,GoPher,Shovel,GroundBeef,GoFish,Checkmate,SnakeEye,MulliganMallet,GiftBag,investment,LoanShark,ShieldOfEons,HeartOfCards,DiamondInRough,MagicalHat,EyeOfEons,ScaleOfEons,RingOfEons,KeyOfEons,PuzzleOfEons,NecklaceOfEons,WolfMedallion,GolfClub,PotOfNeed,PotOfGrievance,PotOfPiety]
