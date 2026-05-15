import random

options = ("stone","paper","scissor")
running = True

while running:
    player = None
    computer = random.choice(options)

    while player not in options:
        player = input("Enter a choice (stone/paper/scissor):")

        print(f"player:{player}")
        print(f"Computer:{computer}")

        if player == computer:
            print("It's a Tie!!")
        elif player == "stone" and computer == "paper":
            print("you lose!!")
        elif player == "paper" and computer == "scissor":
            print("you lose!!")
        elif player == "scissor" and computer == "stone":
            print("you lose!!")
        else:
            print("You win!!")

    if not input("Play again (Yes/No):").lower() == "yes":
            running = False

print("Thanks for Playing")