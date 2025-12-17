import random
def spin_row():
    symbols = ['🍒', '🍉', '🍋', '🔔', '⭐']
    result = []

    for symbol in range(3):
        result.append(random.choice(symbols))
    return result

def print_row(row):
    print('*************')
    print(' | '.join(row))
    print('*************')

def get_payout(row, bet):
    if row[0] == row[1] == row[2]:

        if row[0] == '🍒':
            return bet * 3
        elif row[0] == '🍉':
            return bet * 1.5
        elif row[0] == '🍋':
            return bet * 4.3
        elif row[0] == '🔔':
            return bet * 7
        elif row[0] == '⭐':
            return bet * 10

    return 0


def main():
    balance = 100

    print('************************')
    print('Welcome to  Slot machine')
    print('symbols: 🍒 🍉 🍋 🔔 ⭐')
    print('************************')

    while balance >= 0:
        print(f'Current balance: ${balance}')

        bet = input('Enter your bet amount: ')

        if not bet.isdigit():
            print('Enter a valid bet amount')
            continue

        bet = float(bet)
        if bet > balance:
            print('Insufficient balance')
            continue
        if bet <= 0:
            print('bet amount must be greater than zero')
            continue

        balance -= bet

        row = spin_row()
        print('Spinning...\n')
        print_row(row)

        payout = get_payout(row, bet)

        if payout > 0:
            print(f'you won ${payout:.2f}')
        else:
            print(f'you lost ${-bet:.2f}')

        balance += payout

        play_again = input('Would you like to play again? (y/n): ').lower()

        if not play_again == 'y':
            break

    print('******************************************')
    print(f'Game over! your final balance: ${balance}')
    print('******************************************')


if __name__ == "__main__":
    main()