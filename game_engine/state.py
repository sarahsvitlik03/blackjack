"""Shared, mutable game state.

Every module does `from game_engine import state` and reads/writes `state.bal`,
`state.deck`, etc.  Keeping the globals in one place is what lets the rest of the
code live in separate files (a plain `from x import bal` would copy the value
and go stale the first time it changed).
"""

# piles
deck = []             # draw pile (filled and shuffled by game.main())
Gy = []               # discard pile
inventory = []        # up to 3 items the player owns

# money / round tracking
bal = 100
bet = 0
mod_bet = 0           # modified bet
max_bet = 100         # current maximum bet, grows with round count
shopOpen = False
roundcnt = 0
wincnt = 0
losscnt = 0

# item variables / flags
BONflag = False
BONmult = 1
eoeflag = False
roeflag = False
roestand = 17
ringflag = False
wolfflag = False
shieldflag = False
sharkflag = False
sharkmoney = 0
sharkcnt = 0
keyflag = False
jimboflag = False
holoflag = False
