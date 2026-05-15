import random

words = ("apple","orange","banana","coconut","pineapple")

hangman_art = {
    0:("   ",
       "   ",
       "   "),

    1:(" O ",
       "   ",
       "   "),

    2:(" O ",
       " | ",
       "   "),

    3:(" O ",
       "/| ",
       "   "),

    4:(" O ",
       "/|\\",
       "   "),

    5:(" O ",
       "/|\\",
       "/  "),

    6:(" O ",
       "/|\\",
       "/ \\")
}
def display_man(wrong_guesses):
    for line in hangman_art[wrong_guesses]:
        print(line)
    

def display_hint(hint):
    print(" ".join(hint))

def display_answer(answer):
    print(f"The correct answer is: {answer}")
    # print(" ".join(answer))

def main():
    answer = random.choice(words)
    hint = ["_"] * len(answer)
    wrong_guesses = 0
    guessed_letters = set()
    is_running = True


    while is_running:
        display_man(wrong_guesses)
        display_hint(hint)
        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid Input!!")
            continue
        
        if guess in guessed_letters:
            print(f"{guess} is already guessed")
            continue
        
        guessed_letters.add(guess)

        if guess in answer:
            for index in range(len(answer)):
                if answer[index] == guess:
                    hint[index] = guess
        else:
            wrong_guesses += 1

        if "_" not in hint:
            display_man(wrong_guesses)
            display_answer(answer)
            print("Congratulations! you win!")
            is_running = False
        elif wrong_guesses >= len(hangman_art) - 1:
            display_man(wrong_guesses)
            display_answer(answer)
            print("sorry, you lose!")
            is_running = False

if __name__ == '__main__':
    main()