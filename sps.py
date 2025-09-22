import random

options = ["stone", "paper", "scissor"]

while True:
    user = input("Choose stone, paper, or scissor (or 'quit' to stop): ").lower()
    
    if user == "quit":
        print("Thanks for playing!")
        break
    if user not in options:
        print("Invalid choice, try again!")
        continue

    computer = random.choice(options)
    print("Computer chose:", computer)

    if user == computer:
        print("It's a tie!\n")
    elif (user == "stone" and computer == "scissor") or \
         (user == "paper" and computer == "stone") or \
         (user == "scissor" and computer == "paper"):
        print("You win!\n")
    else:
        print("You lose!\n")
