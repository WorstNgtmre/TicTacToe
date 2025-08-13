import random

BOARD = [["-", "-", "-"],["-", "-", "-"],["-", "-", "-"]]


def reset(current_board: list)-> list:
    current_board.clear()
    current_board.extend([row[:] for row in BOARD])
    return current_board

current_board = []
current_board = reset(current_board)

def update_board(current_board: list[list[str]]):
    print(" ","1", "2", "3")
    print("1",current_board[0][0], current_board[1][0], current_board[2][0])
    print("2",current_board[0][1], current_board[1][1], current_board[2][1])
    print("3",current_board[0][2], current_board[1][2], current_board[2][2])

def win_cond(board: list):
    for row in board:
        if row[0] == row[1] == row[2] != "-":
            return row[0]
    
    row1,row2,row3 = board
    for k in range(len(row)):
        if row1[k] == row2[k] == row3[k]  != "-":
            return row2[k]

    if row1[0] == row2[1] == row3[2]  != "-" or row1[2] == row2[1] == row3[0] != "-":
        return row2[1]

def full_board(current_board: list):
    spaces_left = 0
    for row in current_board:
        for cell in row:
            if cell == "-":
                spaces_left += 1
    if spaces_left == 0:
        return True
    else:
        return False

def check(future_board: list, ai_turn: bool):
    winner = win_cond(future_board)
    if winner == "O":
        return 1
    elif winner == "X":
        return -1
    elif full_board(future_board):
        return 0

    if ai_turn:
        best_score = float("-inf")
        for i in range(0,3):
            for j in range(0,3):
                if future_board[i][j] == "-":
                    future_board[i][j] = "O"
                    score = check(future_board,False)
                    future_board[i][j] = "-"
                    best_score = max(best_score, score)
        return best_score
    else:
        best_score = float("inf")
        for i in range(0,3):
            for j in range(0,3):
                if future_board[i][j] == "-":
                    future_board[i][j] = "X"
                    score = check(future_board,True)
                    future_board[i][j] = "-"
                    best_score = min(best_score, score)
        return best_score


update_board(current_board)
first_move = True

while True:

    # Player
    p1 = input("Introduce a coorrdinate you like to change (Ej: 3 2) or x to exit: ")
    if p1 == "x":
        break
    cordp1 = p1.split()
    if len(cordp1) != 2:
        continue
    elif not all(cord.isdigit() == True for cord in cordp1):
        continue
    for i in range(len(cordp1)):
        cordp1[i] = int(cordp1[i])
    if current_board[cordp1[0]-1][cordp1[1]-1] in ("X","O"):
        print("That square is taken! Chose another one.")
        continue

    current_board[cordp1[0]-1][cordp1[1]-1] = "X"
    update_board(current_board)
    if win_cond(current_board) == "X":
        print("You won!")
        current_board = reset(current_board)
        update_board(current_board)
        first_move = True
        continue

    if full_board(current_board):
        print("Its a tie! Reseting board...")
        current_board = reset(current_board)
        update_board(current_board)

    # Computer

    print("Computer thinking...")

    best_score = float("-inf")
    best_move = None

    for i in range(3):
        for j in range(3):
            if current_board[i][j] == "-":
                current_board[i][j] = "O"
                score = check(current_board, False)
                current_board[i][j] = "-"
                if score > best_score:
                    best_score = score
                    best_move = [i,j]

    current_board[best_move[0]][best_move[1]] = "O"

    update_board(current_board)
    if win_cond(current_board) == "O":
        print("Computer won!")
        current_board = reset(current_board)
        update_board(current_board)
        first_move = True
        continue
    if full_board(current_board):
        print("Its a tie! Reseting board...")
        current_board = reset(current_board)
        update_board(current_board)

