import random

lowest = 1
highest = 100
answer = random.randint(lowest,highest)
guesses = 0
is_running =True

print("---Number Guessing game---")
print(f"Guess any Number between {lowest} and {highest}:")

while is_running:
    guess = input("Enter your guess:")

    if guess.isdigit():
        guess = int(guess)
        guesses += 1

        if guess<lowest or guess>highest:
            print("It is out of range!!")
            print(f"Enter the number between {lowest} and {highest}:")
        
        elif guess<answer:
            print("Too Low!! try Again")
        elif guess>answer:
            print("Too high!! try Again")
        else:
            print("Correct!!")
            print(f"The Answer is:{answer} \n Number of guesses is:{guesses}")
            is_running = False
    else:
        print("Inavlid guess!!")
        print(f"Please Enter the Number between {lowest} and {highest}")