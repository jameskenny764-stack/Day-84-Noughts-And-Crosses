board = [
    '1','2','3','4','5','6','7','8','9'
]
def print_board():
    print('|', board[0], '|', board[1], '|', board[2], '|')
    print('|', board[3], '|', board[4], '|', board[5], '|')
    print('|', board[6], '|', board[7], '|', board[8], '|')
welcome_message = 'Welcome to Noughts and Crosses!'

def check_winner():
    if board[0] == board[1] == board[2]:
        return True
    elif board[3] == board[4] == board[5]:
        return True
    elif board[6] == board[7] == board[8]:
        return True
    elif board[0] == board[3] == board[6]:
        return True
    elif board[1] == board[4] == board[7]:
        return True
    elif board[2] == board[5] == board[8]:
        return True
    elif board[0] == board[4] == board[8]:
        return True
    elif board[2] == board[4] == board[6]:
        return True
    else:
        return False

def check_draw():
    for square in board:
        if square not in ['X', 'O']:
            return False  # ← a number still exists, game not over
    return True  # ← no numbers left, all squares filled

#Beginning of game
print(f'\n{welcome_message}')
print_board()
print('\n')
player_1 = input('Please type the name of Player 1: ').capitalize()
print(f'{player_1}, you will be crosses (X)')
print('\n')
player_2 = input('Please type the name of Player 2: ').capitalize()
print(f'{player_2}, you will be noughts (O)')
print('\n')
print_board()

#Game
game_on = True
while game_on:

    while True:
        try:
            choice = int(input(f'{player_1}, please choose a number between 1 and 9: '))
            if board[choice - 1] in ['X', 'O']:
                print('That square is already taken, choose again!\n')
            else:
                board[choice - 1] = 'X'
                break
        except (ValueError, IndexError):
            print('Please type a number between 1 and 9')
    print('\n')
    print_board()
    if check_winner():
        print(f'{player_1}, you won!')
        break
    if check_draw():
        print(f'{player_1} and {player_2} drew!')
        break
    print('\n')

    while True:
        try:
            choice = int(input(f'{player_2}, please choose a number between 1 and 9: '))
            if board[choice - 1] in ['X', 'O']:
                print('That square is already taken, choose again!\n')
            else:
                board[choice - 1] = 'O'
                break
        except (ValueError, IndexError):
            print('Please type a number between 1 and 9')
    print('\n')
    print_board()
    if check_winner():
        print(f'{player_2}, you won!')
        break
    if check_draw():
        print(f'{player_1} and {player_2} drew!')
        break
    print('\n')




