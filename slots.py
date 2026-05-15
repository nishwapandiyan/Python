import random

def spin_row():
    Symbols = ['🍒','🍉','🍋','⭐','🔔']

    return[random.choice(Symbols) for _ in range(3)]

def print_row(row): 
    print("**************")
    print("   ".join(row))
    print("**************")

def get_payout(row,bet):
    if row[0] == row [1] == row[2]:
        if row[0] == '🍒':
            return bet * 3
        elif row[0] == '🍉':
            return bet * 4
        elif row[0] == '🍋':
            return bet * 5
        elif row[0] == '⭐':
            return bet * 10
        elif row[0] == '🔔':
            return bet * 20
    return 0

def main():
    balance = 100

    print("***********************")
    print("Welcome to Slots game!!")
    print("🍒  🍉  🍋  ⭐  🔔")
    print("***********************")

    while balance > 0:
        print(f"Current balance:${balance}")

        bet = input("Enter the bet amount:")

        if not bet.isdigit():
            print("Please Enter the Valid Number!!")
            continue

        bet = int(bet)

        if bet > balance:
            print("Insufficient Balance")
            continue

        elif bet <= 0:
            print("Bet should be Greater than zero")
            continue

        balance -= bet

        row = spin_row()
        print_row(row)

        payout = get_payout(row, bet)

        if payout > 0:
            print(f"You won ${payout}")
        else:
            print("Sorry you lose!!")

        balance += payout

        play_Again = input("Wants to Play Again(Y/N)?").upper()

        if play_Again != 'Y':
            break

    print(f"Your Final Balance is ${balance}")

    print("Thanks for playing!!!")

if __name__ == '__main__':
    main()
