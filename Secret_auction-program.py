from replit import clear
import os

print("Welcome to the secret auction program!")

more_bidder = True
bidder_dictionary = {}


def highest_bid(bidding_record):
    highest_bid = 0
    winner = ""
    for bidder in bidding_record:
        bid_amount = bidding_record[bidder]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder
    print(f"The winner is {winner} with a bid of ${highest_bid}.")


while more_bidder:
    name = input("What is your name?: ")
    price = int(input("What's your bid?: $"))
    bidder_dictionary[name] = price
    bidding_more = input("Are there any other bidders? Type 'yes' or 'no'.").lower()
    if bidding_more == "no":
        more_bidder = False
        highest_bid(bidder_dictionary)
    elif bidding_more == "yes":
        os.system('cls')







