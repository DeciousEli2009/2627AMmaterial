#imports
import random

print("Hey!! This program was made by Eli Decious and it is very cool!! It draws a random card out of a 52 card deck! This does not include jokers but it does have every card.")

input("Press enter to draw a card!!") #this is honestly just for flavor. The input statement does absolutely nothing it just makes it feel like the user is "drawing" from a deck. 
#This is the list for all possible numbers Ace-King in the deck
number = ["Ace","2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"]

#This is the list for all colors/suits you can get in the deck
suits = ["Clubs","Diamonds","Hearts","Spades"]

card = number[random.randint(0,12)] #calls a random number
card1 = suits[random.randint(0,3)] #calls a random suit

print(f"The card is the {card} of {card1}") #uses a fancy string to print the chosen random number and suit













