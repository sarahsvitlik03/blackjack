"""Balance display and bet entry."""

from game_engine import state
from game_engine.ui import GREEN, RESET, tw


def balprint():
    tw(f"Your current balance: {GREEN}${state.bal}{RESET}")

def betset():
    while True:
        balprint()
        print(f"\nHow much would you like to bet?  MAX: ${state.max_bet}")
        dollar = input("> ").strip()
        
        if not dollar.isdigit():                                                  # invalid inputs
            print("Invalid input. Type a valid dollar amount to bet.")
            continue
            
        state.bet = int(dollar)
        if state.bet > state.bal:                                                             # invalid bets
            print(f"You cannot bet ${state.bet}. You only have ${state.bal} available.")
            continue
        if state.bet <= 0:
            print("Your bet must be greater than $0.")
            continue
        if state.bet > state.max_bet:
            print(f"Your bet cannot exceed the current maximum bet of ${state.max_bet}.")
            continue

        print(f"Your bet for this hand will be ${state.bet}. Is that correct? (Y/N)")   # confirm valid bet
        conf = input("> ").strip().lower()
        
        if conf in ("yes", "y",""):
            state.bal-=state.bet
            print("Bet locked in. Let's play.\n")
            break
        else:
            print("Let's adjust your bet.")
            continue
