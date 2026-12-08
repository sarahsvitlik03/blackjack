"""Round flow, win/lose/push outcomes, and the main game loop."""

import random as R
from game_engine import state
from game_engine.ui import (
    BLUE, BOLD, GREEN, MAGENTA, RED, RESET, YELLOW, asterisks, fast_tw, intro,
    slow_tw, tilda, tw,
)
from game_engine.cards import Holo, Joker, RockCard, STANDARD_DECK, dealer, player, redeck
from game_engine.items import Rock, loansharkcheck, ringcheck, shieldact, shieldcheck, wolfcheck
from game_engine.quotes import loss_quote, tie_quote, win_quote
from game_engine.betting import balprint, betset
from game_engine.shop import inv, shop, shopstatus


# round outcomes, will be returned to break round()'s while loop, go to next round
def win():
    state.wincnt+=1
    tw(f"\n{YELLOW}{BOLD}You win!{RESET}")

    if state.BONflag==True:
        print(f"\n{GREEN}The '_______ or Nothing' effect of your item activates. Your winnings are multiplied.{RESET}")
        winnings = state.BONmult*state.bet
    else:
        winnings = 2*state.bet
    state.bal += winnings
    tw(f"\nYou bet {GREEN}${state.bet}.{RESET} You have won {GREEN}${winnings}{RESET}.")
    balprint()
    win_quote()
    state.bet=0

def lose():
    state.losscnt+=1
    tw(f"\n{RED}{BOLD}You lose.{RESET}")
    
    shieldact()

    if state.BONflag==True:
        tw("The '_______ or Nothing' effect of your item activates. You'll lose no money from this hand.")
        state.bal += state.bet
        state.BONflag = False
        state.BONmult = 1

    balprint()
    loss_quote()
    state.bet=0

def push():
    tw(f"\n{GREEN}{BOLD}Push.{RESET}")
    state.bal+=state.bet
    tw(f"\nYou receive your bet back.")
    balprint()
    tie_quote()
    state.bet=0

def gameover():
    slow_tw(f'\n{RED}...The Dealer looks at you grimly."{RESET}')
    tw('"You`re broke," he says. "I thought you would be more fun. Get out of here, deadbeat."')
    tw("The trapdoor beneath you opens up, and you barely hear your own scream as you plummet into the void.")
    slow_tw(f"\n{YELLOW}{BOLD}Thanks for playing.{RESET}\n")


def play_round():

    #reset everything
    state.shopOpen=True
    player.clearhand()
    dealer.clearhand()
    state.eoeflag=False


    # adjust max bet every 5 wins
    if state.roundcnt > 1 and state.roundcnt % 5 == 0:
        state.max_bet = int(state.max_bet * 1.5)
        asterisks(fast_tw)(f"\n {GREEN}! The maximum bet is now ${state.max_bet}. !{RESET}")

    # entire round sequence
    while True:
        state.roundcnt+=1
        print(tilda)
        tw(f"\t{YELLOW}~~~  Round {state.roundcnt}  ~~~{RESET}")
        print(tilda)

        betset()

        # inital draws
        player.draw()

        dealer.draw()
        player.draw()
        if len(state.deck)==0:                
            redeck()
        if Rock not in dealer.hand:
            dealer.hand.append(state.deck[0])            # draw() does not account for dealer's hidden card, draw() reveals what's drawn
            tw("The Dealer draws a hidden card.")
            del state.deck[0]

        #check for blackjacks
        if player.score == 21 and dealer.score == 21:
            slow_tw(f"\nThe Dealer flips his hidden card: the {dealer.hand[1]}.")
            tw(f"{BLUE}\nYou both have Blackjack!{RESET}")
            tw('\n"The Dealer: "Are you kidding me!?"')

            # pot of grievance quick play
            pog_item = next((item for item in state.inventory if item.name == "Pot of Grievance"), None)
            
            if pog_item is not None:
                while True:
                    tw("\nYou have a Pot of Grievance. Would you like to use it right now? (Y/N)")
                    tw('\nThe Dealer: "ARE YOU SERIOUS!?!?"')
                    sel = input("> ").strip().lower()
                    
                    if sel in ("yes", "y"):
                        pog_item.use()
                        if dealer.score == 21:
                            slow_tw(f"\nThe Dealer's Blackjack stands. His cards are {dealer}.")
                            tw("He looks relieved.")
                            return push()
                        tw("\nThe Dealer's Blackjack is broken!")
                        if player.score == 21:
                            tw("Blackjack!")
                            return win()
                        break 
                        
                    elif sel in ("no", "n"):
                        return push()
                    else:
                        tw("Invalid input. Please enter Y or N.")

            return push()
        elif player.score == 21:
            tw("\nBlackjack!!!")
            tw("\nThe Dealer slams his palm on the table, shakes his head.")
            return win()
        elif dealer.score == 21:
            slow_tw(f"\nThe Dealer flips his hidden card: the {dealer.hand[1]}.")
            tw(f"\nThe Dealer has Blackjack.")
            tw("\nThe Dealer: 'Oof, bad luck! Ha, ha.'")
            
            # 1. Find the actual item instance in inventory
            pog_item = next((item for item in state.inventory if item.name == "Pot of Grievance"), None)
            
            if pog_item is not None:
                while True:
                    tw("You have a Pot of Grievance. Would you like to use it right now? (Y/N)")
                    tw('The Dealer: "Are you serious!?!?"')
                    sel = input("> ").strip().lower()
                    
                    if sel in ("yes", "y"):
                        pog_item.use()
                        if dealer.score == 21:
                            slow_tw(f"The Dealer draws the {dealer.hand[0]}.")
                            tw("\nThe Dealer's Blackjack stands!")
                            return lose()
                        tw("\nThe Dealer's Blackjack is broken!")
                        tw('The Dealer: "I do NOT believe this!"')
                        break
                    elif sel in ("no", "n"):
                        return lose()
                    else:
                        tw("Invalid input. Please enter Y or N.")
                break     # continue to normal round menu
                
            else:    # player doesn't have PoG
                return lose()

        # other checks
        while True:
            if state.holoflag==True:
                if Holo in player.hand:
                    asterisks(print)(f"You have drawn the {Holo}!")
                    state.holoflag=False
                    state.bal += state.max_bet
                    print(f"\nYou have received ${state.max_bet}!")
                elif Holo in dealer.hand:
                    print(f"\nThe Dealer has drawn the {Holo}!")
                    tw('The Dealer: "Well, well, well!"')
                    tw("He tears it in half and draws a new card.")
                    dealer.hand.remove(Holo)
                    dealer.hand.append(state.deck[0])

            # alternate win/lose conditions
            
            if state.jimboflag==True:
                if Joker in player.hand:
                    asterisks(print)(f"You have drawn the {Joker}!")
                    return win()
                elif Joker in dealer.hand:
                    tw('The Dealer: "Wanna hear a joke?"')
                    asterisks(print)(f"The Dealer has drawn the {Joker}.")
                    tw('The Dealer: "Hah!"')
                    return lose()

            # player turn
        
            print(f"\nYour cards are the {player}.")
            print(f"Your hand's score is {YELLOW}{player.score}{RESET}.")
            # display dealer's hand
            if state.eoeflag==True:
                print(f"\nThe Dealer has the {dealer.hand[0]} and the {dealer.hand[1]}.")
                print(f"The Dealer's hand score is {dealer.score}.")
            else:
                print(f"\nThe Dealer has the {dealer.hand[0]} and a hidden card.")

            shopstatus()

            tw(f"\n\t{MAGENTA}~~~ Your Turn ~~~{RESET}")
            fast_tw("\n1. Hit - Draw a card from the deck")
            fast_tw("2. Stay - End your turn")
            fast_tw("3. Items - View, use, or sell items you've purchased")
            if state.shopOpen==True:
                fast_tw("4. Shop - Enter the Item Shop")

            wolfcheck()
            ringcheck()
            shieldcheck()

            tw("\nChoose an option by number or name.")
            choice = input("> ").strip().lower()
        
            if choice in ("1", "hit", "h"):
                if player.score>21:
                    tw("You cannot hit on a busted hand. You may still visit the shop or use an item, if you wish.")
                else:
                    player.draw()
            elif choice in ("2", "stay"):
                tw("You have chosen to stay.")
                tw(f"Your hand's score is {YELLOW}{player.score}{RESET}.")
                if player.score > 21:
                    tw("Bust.")
                    return lose()
                break  
            elif choice in ("3", "items","i"):
                inv()
            elif state.shopOpen == True and choice in ("4", "shop","s"):
                shop()
            else:
                # Catches strings that don't match, or an input of "4" while the shop is closed
                tw("Invalid selection. Please choose a valid option.")
            # continues the while loop until stay is selected

        # after stay: dealer's turn
        tw('\nThe Dealer: "My turn."')
        if state.eoeflag==True:
            tw(f"\nThe Dealer has the {dealer.hand[0]} and the {dealer.hand[1]}.")
            tw(f"\nThe Dealer's hand score is {RED}{dealer.score}{RESET}.")
        else:
            if dealer.score >=18:
                tw(f"\nThe Dealer has the {dealer.hand[0]}.")
                slow_tw(f"He flips his hidden card: the {dealer.hand[1]}.")
                tw(f"\nThe Dealer's hand score is {RED}{dealer.score}{RESET}.")
            else:
                tw(f"\nThe Dealer has the {dealer.hand[0]}.")
                tw(f"He flips his hidden card: the {dealer.hand[1]}.")
                tw(f"\nThe Dealer's hand score is {RED}{dealer.score}{RESET}.")

        while True:
            if dealer.score > 21:
                tw(f"\n{GREEN}The Dealer busts!{RESET}")
                return win()
            elif dealer.score == 17 and dealer.is_soft:
                if RockCard not in dealer.hand:
                    tw("\nThe Dealer has a soft 17 and hits.")
                    dealer.draw()
                    continue
                else:
                    break
            elif dealer.score >= 17:
                tw(f"\nThe Dealer stays on {dealer.score}.")
                break
            else:
                if RockCard not in dealer.hand:
                    tw(f"\nThe Dealer has {dealer.score} and hits.")
                    dealer.draw()
                else:                                      # continue until dealer stays
                    break

        # calc scores
        pdif = 21-player.score
        ddif = 21-dealer.score
        if pdif > ddif:
            tw(f"Your score is {player.score}. The Dealer's score is {dealer.score}.")
            return lose()
        elif pdif == ddif:
            tw(f"Your score is {player.score}. The Dealer's score is {dealer.score}.")
            return push()
        elif pdif < ddif:
            tw(f"Your score is {player.score}. The Dealer's score is {dealer.score}.")
            return win()


def main(show_intro=False):
    if show_intro:
        intro()
    state.deck[:] = STANDARD_DECK      # fresh deck, shuffled once at the start of the game
    R.shuffle(state.deck)
    while True:
        play_round()
        loansharkcheck()
        if state.bal <= 0:
            gameover()
            break


if __name__ == "__main__":
    main()
