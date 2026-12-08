"""Cards, the standard deck, and the CARDHAND class (player / dealer hands)."""

import random as R
from game_engine import state
from game_engine.ui import BLUE, GREEN, MAGENTA, PURPLE, RED, RESET, YELLOW, tw


# cards and deck
class CARD:
    def __init__(self, name, value, rank, suit):
        self.name=name
        self.value=value
        self.suit=suit
        self.rank=rank

    def __int__(self):
        return self.value
    
    def __str__(self):
        if self.suit in ("Hearts","Diamonds"):
            cardname = f"{RED}{self.name}{RESET}"
        elif self.suit in ("Spades","Clubs"):
            cardname = f"{BLUE}{self.name}{RESET}"

        elif self.suit=="Joker":
            cardname=f"{GREEN}J{PURPLE}o{GREEN}k{PURPLE}e{GREEN}r{RESET}"
        elif self.suit=="Holo":
            cardname=f"{YELLOW}H{MAGENTA}o{YELLOW}l{BLUE}o {MAGENTA}C{YELLOW}a{BLUE}r{YELLOW}d{RESET}"
        else:
            cardname = self.name
        return cardname

    def discard(self, location):
        if self in location:
            state.Gy.append(self)
            location.remove(self)
            return

class GHOSTCARD(CARD):                               # temporary cards
    # def __init__(self,name,value,rank,suit):

    def discard(self, location):    # ghost cards should disappear when discarded, not return to discard pile or deck
        if self in location:
            location.remove(self)
            return

ace_hearts   = CARD(f"Ace of Hearts",   11,"Ace",  "Hearts")
two_hearts   = CARD(f"2 of Hearts",     2,"2",  "Hearts")
three_hearts = CARD("3 of Hearts",     3,"3",  "Hearts")
four_hearts  = CARD("4 of Hearts",     4,"4",  "Hearts")
five_hearts  = CARD("5 of Hearts",     5,"5",  "Hearts")
six_hearts   = CARD("6 of Hearts",     6,"6",  "Hearts")
seven_hearts = CARD("7 of Hearts",     7,"7",  "Hearts")
eight_hearts = CARD("8 of Hearts",     8,"8",  "Hearts")
nine_hearts  = CARD("9 of Hearts",     9,"9",  "Hearts")
ten_hearts   = CARD("10 of Hearts",   10,"10",  "Hearts")
jack_hearts  = CARD("Jack of Hearts", 10,"Jack",  "Hearts")
queen_hearts = CARD("Queen of Hearts",10,"Queen",  "Hearts")
king_hearts  = CARD("King of Hearts", 10,"King",  "Hearts")
ace_diamonds   = CARD("Ace of Diamonds",   11, "Ace", "Diamonds")
two_diamonds   = CARD("2 of Diamonds",     2,"2",  "Diamonds")
three_diamonds = CARD("3 of Diamonds",     3,"3",  "Diamonds")
four_diamonds  = CARD("4 of Diamonds",     4,"4",  "Diamonds")
five_diamonds  = CARD("5 of Diamonds",     5,"5",  "Diamonds")
six_diamonds   = CARD("6 of Diamonds",     6,"6",  "Diamonds")
seven_diamonds = CARD("7 of Diamonds",     7,"7",  "Diamonds")
eight_diamonds = CARD("8 of Diamonds",     8,"8",  "Diamonds")
nine_diamonds  = CARD("9 of Diamonds",     9,"9",  "Diamonds")
ten_diamonds   = CARD("10 of Diamonds",   10,"10",  "Diamonds")
jack_diamonds  = CARD("Jack of Diamonds", 10,"Jack",  "Diamonds")
queen_diamonds = CARD("Queen of Diamonds",10,"Queen",  "Diamonds")
king_diamonds  = CARD("King of Diamonds", 10,"King",  "Diamonds")
ace_clubs   = CARD("Ace of Clubs",   11,"Ace",  "Clubs")
two_clubs   = CARD("2 of Clubs",     2,"2",  "Clubs")
three_clubs = CARD("3 of Clubs",     3,"3",  "Clubs")
four_clubs  = CARD("4 of Clubs",     4,"4",  "Clubs")
five_clubs  = CARD("5 of Clubs",     5,"5",  "Clubs")
six_clubs   = CARD("6 of Clubs",     6,"6",  "Clubs")
seven_clubs = CARD("7 of Clubs",     7,"7",  "Clubs")
eight_clubs = CARD("8 of Clubs",     8,"8",  "Clubs")
nine_clubs  = CARD("9 of Clubs",     9,"9",  "Clubs")
ten_clubs   = CARD("10 of Clubs",   10,"10",  "Clubs")
jack_clubs  = CARD("Jack of Clubs", 10,"Jack",  "Clubs")
queen_clubs = CARD("Queen of Clubs",10,"Queen",  "Clubs")
king_clubs  = CARD("King of Clubs", 10,"King",  "Clubs")
ace_spades   = CARD("Ace of Spades",   11,"Ace",  "Spades")
two_spades   = CARD("2 of Spades",     2,"2",  "Spades")
three_spades = CARD("3 of Spades",     3,"3",  "Spades")
four_spades  = CARD("4 of Spades",     4,"4",  "Spades")
five_spades  = CARD("5 of Spades",     5,"5",  "Spades")
six_spades   = CARD("6 of Spades",     6,"6",  "Spades")
seven_spades = CARD("7 of Spades",     7,"7",  "Spades")
eight_spades = CARD("8 of Spades",     8,"8",  "Spades")
nine_spades  = CARD("9 of Spades",     9,"9",  "Spades")
ten_spades   = CARD("10 of Spades",   10,"10",  "Spades")
jack_spades  = CARD("Jack of Spades", 10,"Jack",  "Spades")
queen_spades = CARD("Queen of Spades",10,"Queen",  "Spades")
king_spades  = CARD("King of Spades", 10,"King",  "Spades")

Joker=GHOSTCARD("Joker",0,"Joker","Joker")
Holo=GHOSTCARD("Holo Card",0,"Holo","Holo")
RockCard=GHOSTCARD("the Rock",0,"Rock","Rock")
EnergyCard=GHOSTCARD("Energy Card",1,"Energy","Energy")


STANDARD_DECK = (
    ace_hearts, two_hearts, three_hearts, four_hearts, five_hearts, six_hearts, seven_hearts, eight_hearts, nine_hearts, ten_hearts, jack_hearts, queen_hearts, king_hearts,
    ace_diamonds, two_diamonds, three_diamonds, four_diamonds, five_diamonds, six_diamonds, seven_diamonds, eight_diamonds, nine_diamonds, ten_diamonds, jack_diamonds, queen_diamonds, king_diamonds,
    ace_clubs, two_clubs, three_clubs, four_clubs, five_clubs, six_clubs, seven_clubs, eight_clubs, nine_clubs, ten_clubs, jack_clubs, queen_clubs, king_clubs,
    ace_spades, two_spades, three_spades, four_spades, five_spades, six_spades, seven_spades, eight_spades, nine_spades, ten_spades, jack_spades, queen_spades, king_spades,
)

def redeck():
    """Refill the draw pile with a fresh shuffled deck and clear the discard pile."""
    tw("Deck's empty. Refilling and shuffling...")
    state.deck[:] = STANDARD_DECK      # in-place so every module sees the same list
    R.shuffle(state.deck)
    state.Gy.clear()

def search(crit):
    for card in state.deck:
        if card.suit.lower() == crit.lower():                                   # suit
            return card
        if hasattr(card, "rank") and str(card.rank).lower() == crit.lower():    # rank
            return card
    return None

class CARDHAND:
    def __init__(self, drewstr):
        self.drew=drewstr
        self.hand=[]

    def __str__(self):
        if not self.hand:
            return "nothing"
        cards = [str(card) for card in self.hand]
        if len(cards) == 1:
            return cards[0]
        elif len(cards) == 2:
            return f"{cards[0]} and {cards[1]}"
        else:
            return ", ".join(cards[:-1]) + f", and {cards[-1]}"

    def __int__(self):
        return self.score

    def __iter__(self):
        return iter(self.hand)
    
    @property
    def handsize(self):
        return len(self.hand)
    
    @property
    def score(self):
        total = 0
        aces = 0
        for card in self.hand:       # ace logic
            total += card.value
            if card.value == 11:
                aces += 1
        while total > 21 and aces > 0:
            total -= 10
            aces -= 1
        return total

    @property
    def is_soft(self):
        min_score = sum(1 if card.value == 11 else card.value for card in self.hand)   # Calculate what the hand would be if every Ace was forced to be worth 1
        
        # If the actual score is higher than the minimum score, it means at least one Ace is actively being counted as an 11 -> is soft
        return self.score > min_score     # true (is soft) or false (not soft)

    def draw(self):
        if RockCard in self.hand:
            print(f"{RED}{self.drew} nothing, due to the effect of the rock.{RESET}")
            return
        else:
            if len(state.deck)==0:
                redeck()
            self.hand.append(state.deck[0])
            tw(f"{self.drew} the {state.deck[0]}.")
            del state.deck[0]
            return

    def clearhand(self):
        state.Gy.append(self.hand)
        while self.hand:
            self.hand[0].discard(self.hand)


player=CARDHAND("You draw")
dealer=CARDHAND("The Dealer draws")
