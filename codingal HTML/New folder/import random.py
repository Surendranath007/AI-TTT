import random

board = [' ' for x in range(9)]

def draw_board():
    print(" {} | {} | {}".format(board[0], board[1], board[2]))
    print("---+---+---")
    print(" {} | {} | {}".format(board[3], board[4], board[5]))
    print("---+---+---")
    print(" {} | {} | {}".format(board[6], board[7], board[8]))

def player_move(icon):
    print("Your turn player {}".format(icon))
    choice = int(input("Enter your move (0-8): ").strip())
    if board[choice] == " ":
        board[choice] = icon
    else:
        print()
        print("That space is taken! Please select another cell.")
        player_move(icon)

def is_victory(icon):
    if (board[0] == icon and board[1] == icon and board[2] == icon) or \
       (board[3] == icon and board[4] == icon and board[5] == icon) or \
       (board[6] == icon and board[7] == icon and board[8] == icon) or \
       (board[0] == icon and board[3] == icon and board[6] == icon) or \
       (board[1] == icon and board[4] == icon and board[7] == icon) or \
       (board[2] == icon and board[5] == icon and board[8] == icon) or \
       (board[0] == icon and board[4] == icon and board[8] == icon) or \
       (board[2] == icon and board[4] == icon and board[6] == icon):
        return True
    else:
        return False

def is_tie():
    if " " not in board:
        return True
    else:
        return False

def computer_move(icon):
    print("Computer's turn")

    # Check whether the player can win in the next move
    # and block them.
    for i in range(9):
        if board[i] == " ":
            board[i] = "X"
            if is_victory("X"):
                board[i] = icon
                return
            else:
                board[i] = " "

    # Move to any random empty cell.
    possible_moves = [i for i, x in enumerate(board) if x == " "]
    move = random.choice(possible_moves)
    board[move] = icon

while True:
    draw_board()
.    player_move("X")
    draw_board()

    if is_victory("X"):
        print("X wins! Congratulations!")
        break
    elif is_tie():
        print("It's a tie!")
        break

    computer_move("O")
    draw_board()

    if is_victory("O"):
        print("O wins! Congratulations!")
        break
    elif is_tie():
        print("It's a tie!")
        break  