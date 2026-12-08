"""The Item Shop and the player's inventory menu."""

import random as R
from game_engine import state
from game_engine.ui import GREEN, MAGENTA, RED, RESET, tilda, tw
from game_engine.items import ShavingRazor, investment, itemlist
from game_engine.betting import balprint


def shopstatus():
    if state.shopOpen==True:
        tw(f"\nThe Item Shop is {GREEN}open{RESET}. Enter 'Shop' to see what's available.")
        return True
    else:
        tw(f"\nThe Item Shop is {RED}closed.{RESET}")
        return False
def shop():

    shop_items = R.sample(itemlist,3)
    shop_items.append(ShavingRazor)
    shop_items[0].sold=False
    shop_items[1].sold=False
    shop_items[2].sold=False
    shop_items[3].sold=False

    while True:
        print(tilda)
        tw(f"\t{GREEN}~~~ The Item Shop ~~~{RESET}\n")
        
        for i, item in enumerate(shop_items, 1):       # list shop items
            sold_label = " ~ SOLD ~ " if item.sold else ""
            print(f"{i}. {sold_label}{item.name} - Price: ${item.value} - {item.desc()}")
        print("\n")
        balprint()
        tw("\nEnter the item number or name to buy.")
        tw("Enter 'Exit' to leave the shop.")
        sel = input("> ").lower().strip()
        
        if sel == "exit" or sel=="":
            while True:
                print("Are you sure you want to leave the shop? You won't be allowed to enter again until next round. (Y/N)")
                exitconf = input("> ").lower().strip()
                if exitconf in ("y","yes",""):
                    state.shopOpen = False
                    print(tilda)
                    return
                else:
                    break
        
        choice = None

        if len(state.inventory)>=3:
            print("Nope. Your inventory is full.")
            continue
        
        if sel.isdigit():
            index = int(sel) - 1
            if 0 <= index < len(shop_items):
                choice = shop_items[index]
        else:
            for item in shop_items:
                if item.name.lower() == sel:
                    choice = item
                    break
        
        if choice is None:
            tw("Item not found.")
            continue
        
        if choice.sold:
            tw("You already bought that.")
            continue
        
        if state.bal < choice.value:
            tw(f"You don't have enough money. You need ${choice.value} to buy that.")
            continue
        state.bal -= choice.value
        choice.sold = True
        tw(f"\nYou bought the {choice.name} for ${choice.value}.")
        print(f"Remaining balance: ${state.bal}")
        state.inventory.append(choice)

def inv():
    while True:
        if len(state.inventory) == 0:
            print("\nYou have no items.")
            return
        
        tw(f"\n~~~~ {MAGENTA}Your Items{RESET} ~~~~")
        for i, item in enumerate(state.inventory, 1):
            print(f"{i}. {item} - {item.itemdesc}")
        tw(f"\nYour balance: ${state.bal}")
        print("\nEnter the number of the item you want to select (or 'exit' to go back):")
        sel = input("> ").strip().lower()
        
        if sel in ("exit",""):
            return
        
        if not sel.isdigit() or not "exit" or "":
            print("Please enter a valid number or 'exit'.")
            continue
        
        index = int(sel) - 1
        
        if 0 <= index < len(state.inventory):
            item = state.inventory[index]
            
            # use or sell prompt
            while True:
                print(f"\nYou selected: {MAGENTA}{item}{RESET}")
                print("1. Use - Activate the item's effect, then lose the item.")
                print("2. Sell - Sell the item for half its value.")
                print("3. Back")
                
                action = input("> ").strip().lower()
                
                if action in ("1", "use",""):
                    item.use()
                    break  # back to inventory list
                elif action in ("2", "sell"):
                    if item==investment:
                        item.sell(1)
                        break
                    else:
                        item.sell(0.5)
                        break  # back to inventory list
                elif action in ("3", "back", "exit"):
                    break
                else:
                    print("Invalid action. Please choose Use, Sell, or Back.")
        else:
            print("Invalid selection.")
