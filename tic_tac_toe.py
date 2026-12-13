
import math

# Initialize the game board
board = [" " for _ in range(9)]

HUMAN = "X"
AI = "O"

# Display the board
def display_board():
    print()
    for i in range(0, 9, 3):
        print(" " + " | ".join(board[i:i+3]))
        if i < 6:
            print("---+---+---")
    print()

# Check winning combinations
def check_winner(player):
    winning_positions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in winning_positions:
        if board[a] == board[b] == board[c] == player:
            return True

    return False

# Check draw condition
def is_draw():
    return " " not in board

# Minimax algorithm
def minimax(is_maximizing):
    if check_winner(AI):
        return 1

    if check_winner(HUMAN):
        return -1

    if is_draw():
        return 0

    if is_maximizing:
        best_score = -math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = AI
                score = minimax(False)
                board[i] = " "
                best_score = max(score, best_score)

        return best_score

    else:
        best_score = math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = HUMAN
                score = minimax(True)
                board[i] = " "
                best_score = min(score, best_score)

        return best_score

# Find the computer's best move
def computer_move():
    best_score = -math.inf
    best_move = None

    for i in range(9):
        if board[i] == " ":
            board[i] = AI
            score = minimax(False)
            board[i] = " "

            if score > best_score:
                best_score = score
                best_move = i

    if best_move is not None:
        board[best_move] = AI
        print("Computer selected position:", best_move + 1)

# Get human move
def human_move():
    while True:
        try:
            position = int(input("Enter position (1-9): ")) - 1

            if position < 0 or position > 8:
                print("Choose a number between 1 and 9.")
            elif board[position] != " ":
                print("Position already occupied. Try again.")
            else:
                board[position] = HUMAN
                break

        except ValueError:
            print("Please enter a valid number.")

# Main game
def play_game():
    print("===== TIC-TAC-TOE AI =====")
    print("You are X | Computer is O")
    print("Choose positions from 1 to 9.")

    display_board()

    while True:
        human_move()
        display_board()

        if check_winner(HUMAN):
            print("Congratulations! You Win!")
            break

        if is_draw():
            print("Game Draw!")
            break

        computer_move()
        display_board()

        if check_winner(AI):
            print("Computer Wins! Better luck next time.")
            break

        if is_draw():
            print("Game Draw!")
            break

if __name__ == "__main__":
    play_game()
