#GAMBLING MACHINE
import random

def spin_row():
    s = ["🍒", "🍉", "🥭", "🔔", "⭐"]
    results = [random.choice(s) for _ in range(3)]
    return results


def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '🍒':
            return bet * 4
        elif row[0] == '🍉':
            return bet * 3
        elif row[0] == '🥭':
            return bet * 5
        elif row[0] == '🔔':
            return bet * 10
        elif row[0] == '⭐':
            return bet * 20
    return 0
        

def main():

    balance = 100
    print("*************")
    print("Welcome To Python Slots")
    print("Symbols:\n")
    print("🍒 🍉 🥭 🔔 🔔")
    print("*************")
    
    while balance > 0:
        print(f"Current Balance:${balance}")
        bet = input("Place your bet amount: ")

        if not bet.isdigit():
            print("enter a digit to bet")
            continue
        bet = int(bet)
        
        if bet > balance:
            print("Insufficient balance")
            continue
        if bet <= 0:
            print("amount not valid")
            continue

        row = spin_row()
        print("Row:", " ".join(row))
        balance -= bet
        
        payout=get_payout(row,bet)
        
        if payout > 0:
            balance += payout
            print(f"Your Payout is {payout}$")
            print(f"Your Current Balance is {balance}$")
        else:
            print("You have Lost. Bet again to win")

        play_again = input("Do you want to Play Again? (Y/N) ")
        if play_again.strip().upper() != 'Y':
            break


if __name__ == '__main__':
    main()