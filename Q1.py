def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

def check_winner(board, player):
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2 - i] == player for i in range(3)):
        return True
    return False

def alpha_beta(board, depth, alpha, beta, is_max):
    if check_winner(board, "O"):
        return 10 - depth
    if check_winner(board, "X"):
        return depth - 10
    if all(board[i][j] != " " for i in range(3) for j in range(3)):
        return 0

    if is_max:
        best = -100
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "O"
                    score = alpha_beta(board, depth + 1, alpha, beta, False)
                    board[i][j] = " "
                    best = max(best, score)
                    alpha = max(alpha, best)
                    if beta <= alpha:
                        return best
        return best

    best = 100
    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                board[i][j] = "X"
                score = alpha_beta(board, depth + 1, alpha, beta, True)
                board[i][j] = " "
                best = min(best, score)
                beta = min(beta, best)
                if beta <= alpha:
                    return best
    return best

board = [[" " for _ in range(3)] for _ in range(3)]

while True:
    print_board(board)
    row, col = map(int, input("Enter row and column (1-3): ").split())
    row -= 1
    col -= 1

    if row not in range(3) or col not in range(3) or board[row][col] != " ":
        print("Invalid move")
        continue

    board[row][col] = "X"

    if check_winner(board, "X"):
        print_board(board)
        print("You win")
        break

    if all(board[i][j] != " " for i in range(3) for j in range(3)):
        print_board(board)
        print("Match draw")
        break

    best_score = -100
    best_move = None

    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                board[i][j] = "O"
                score = alpha_beta(board, 0, -100, 100, False)
                board[i][j] = " "
                if score > best_score:
                    best_score = score
                    best_move = (i, j)

    board[best_move[0]][best_move[1]] = "O"

    if check_winner(board, "O"):
        print_board(board)
        print("Computer wins")
        break

    if all(board[i][j] != " " for i in range(3) for j in range(3)):
        print_board(board)
        print("Match draw")
        break
