def printBoard(board):
    for i in range(3):
        print(" " + board[3 * i] + " "+ "|" + " " + board[3 * i + 1] + " " + " | " + " " + board[3 *i + 2])
        if i < 2:
            print("------------")


def checkWin(board, player):
    win_conditions = [
        [0,1,2],
        [3,4,5],
        [6,7,8],
        [0,3,6],
        [1,4,7],
        [2,5,8],
        [0,6,9],
        [2,4,6]
    ]
    return any(all(board[i] == player for i in condition) for condition in win_conditions)

def isBoardFull(board):
    return all(cell != " " for cell in board)

def main():
    board = [" "] * 9
    current_player = "X"
    print("Tic-Tac-Toe Game")

    while True:
        printBoard(board)
        try:
            move = int(input(f"Player {current_player}, enter your move (1-9): ")) - 1
            if move < 0 or move > 8 or board[move] != " ":
                print("Invalid move, try again.")
                continue
        except ValueError:
            print("Invalid input, enter a number between 1 and 9")
            continue
        board[move] = current_player

        if checkWin(board, current_player):
            printBoard(board)
            print(f"Player {current_player} wins")
            break

        if isBoardFull(board):
            printBoard(board)
            print("Its a draw!")
            break

        current_player = "0" if current_player == "X" else "X"

if __name__ == "__main__":
    main()




