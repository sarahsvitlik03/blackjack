"""Dealer one-liners for wins, losses, ties and new rounds."""

import random as R
from game_engine.ui import tw


#general functions
def win_quote():
    quotes=["Whaddya want, a boutonniere?",
            "Oh, look at you. All excited.",
            "No round of applause-- Casino's empty.",
            "I'm so proud of you. Don't let this go to your head-- it'll rattle around like a pebble in a bucket.",
            "I'd say you earned this, but we both know luck did 90 percent of the heavy lifting.",
            "Even a broken clock is right twice a day.",
            "Winner, winner, chicken dinner.",
            "What you've just done is one of the most insanely idiotic things I have ever seen. \nAt no point in your rambling, incoherent play were you even close to anything that could be considered a rational thought. \nEveryone in this room is now dumber for having seen it.",
            "You're a can't-lose operator, aren't you, pal? You get it all, don't you?",
            "The House always... oh.",
            "Take the money and bet.",
            "The winner takes it all.",
            "*The Dealer is silent, but slowly, begrudgingly tips a thumb up.*",
            "Well done.",
            "Well played.",
            "Is it morning yet?",
            "Ever gonna let ME win?",
            "Winner, WINNER! We've got a winner here! ...See, nobody cares.",
            "Dumb luck.",
            "Beginners' luck.",
            "You're welcome.",
            "With great money comes great blackjack.",
            "We have a winner.",
            "Victory is yours, this time.",
            "How did you do that?",
            "Damn.",
            "I let you have that one.",
            "Oh my god, I'm THROWING!",
            "The Force is strong with this one..."
            ]
    tw(f'\n"{R.choice(quotes)}"\n')

def loss_quote():
    quotes=["You made a wager-- you lost. You made another one-- you lost again. End of story.", 
            "It's better to have gambled and lost than to have never gambled at all.", 
            "Losing is easy, young man, winning is harder.", 
            "Shallow men believe in luck. Strong men believe in cause and effect.", 
            "When it rains, it pours.", "At gambling, the deadly sin is to mistake bad play for bad luck.", 
            "Destiny is a good thing to accept when it's going your way. When it isn't, don't call it destiny; call it injustice, treachery, or simple bad luck.",
            "bool win = false;",
            "Better luck next time. There will be a next time, won't there?",
            "If at first you don't succeed...",
            "Thank you for your time. And money.",
            "Error 404, victory not found.",
            "You're going to let that stop you?",
            "Why so serious?",
            "All these moments will be lost in time, like tears in rain.",
            "You never know what worse luck your bad luck has saved you from.",
            "No crying in the casino.",
            "I may take your money, but I'll never take your freedom.",
            "All you had to do was win the damned hand, CJ!",
            "I used to be a gambler like you.",
            "When life gives you lemons, don't make lemonade! Make life take the lemons back!",
            "The House always wins.",
            "A loser is you!",
            "All your money are belong to us.",
            'A horse walks out of the casino. The valet says, "Why the long face?"',
            "Winners never quit, and quitters never win, but people who never win and never quit are idiots.",
            "I don't think about you at all.",
            "The loser has to fall.",
            'The Cards will decide your fate." "...I am the Cards.',
            "Don't blame me.",
            "This was a triumph! I'm making a note here: huge success. It's hard to overstate my satisfaction.",
            "You're not a bad person... you just have bad luck.",
            "Checkmate.",
            "Thank you for gambling with us.",
            "None leave the slaughterhouse-- not alive!",
            "You either die a hero, or live long enough to lose all your money at Blackjack.",
            "Gonna cry?"
            ]
    tw(f'\n"{R.choice(quotes)}"\n')

def tie_quote():
    quotes=["I'm paid by the hour.",
            "Did you just say a draw is worse than a loss? Don't be... pushy.",
            "Stalemate.",
            "Push."
            "Tie.",
            "Draw. As in tie, not draw a card.",
            "Blah!",
            "Anticlimatic-- nice going.",
            "BOOORRRINGGGG.",
            "I just saved you from losing. How about a 'thank you'?"
    ]
    tw(f'\n"{R.choice(quotes)}"\n')

def again_quote():
    quotes=["Again.",
            "Another.",
            "Let's go again.",
            "Let's continue.",
            "Let's keep going.",
            "More.",
            "MORE!!!!",
            "THE CYCLE CONTINUES.",
            "Don't quit while you're behind. Or ahead. Never quit.",
            "Keep calm and gamble on.",
            "I'm paid by the hour.",
            "May the Force be with you.",
            "A deck is like a box of chocolates. You never know what you're gonna get."
            "Keep your friends close, and your cards closer.",
            "You've got to ask yourself one question: 'Do I feel lucky?' Well, do you, punk?",
            "Go ahead. Make my day.",
            "All we have to decide is what to do with the time that is given us. You should gamble some more.",
            "Greed, for lack of a better word, is good.",
            "THIS IS NOT AN EXIT.",
            "A million dollars isn't cool. You know what's cool? A billion dollars.",
            "Decks are like onions. Onions have layers, decks have layers.",
            "I have all the characteristics of a human being: flesh, blood, skin, hair; but not a single, clear, identifiable emotion, except for greed. \nDisgust? No, I don't judge people-- bad for business.",
            "What are you waiting for, Chinese New Year? Go, go, go!",
            "A true friend never tells you to stop doing what you enjoy."
            ]
    tw(R.choice(quotes)+"\n")
