board = [" "] * 9

def print_board():
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])
    print()

def win(p):
    w = [(0,1,2),(3,4,5),(6,7,8),
         (0,3,6),(1,4,7),(2,5,8),
         (0,4,8),(2,4,6)]
    return any(board[a]==board[b]==board[c]==p for a,b,c in w)

# Alpha-Beta Minimax
def minimax(isMax, alpha, beta):
    if win("O"): return 1
    if win("X"): return -1
    if " " not in board: return 0

    if isMax:
        best = -999
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                best = max(best, minimax(False, alpha, beta))
                board[i] = " "
                alpha = max(alpha, best)
                if beta <= alpha:
                    break
        return best
    else:
        best = 999
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                best = min(best, minimax(True, alpha, beta))
                board[i] = " "
                beta = min(beta, best)
                if beta <= alpha:
                    break
        return best

def best_move():
    bestVal = -999
    move = -1
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            val = minimax(False, -999, 999)
            board[i] = " "
            if val > bestVal:
                bestVal = val
                move = i
    return move

# Game loop
while True:
    print_board()
    pos = int(input("Enter position (0-8): "))
    board[pos] = "X"

    if win("X"):
        print_board(); print("You Win"); break
    if " " not in board:
        print("Draw"); break

    ai = best_move()
    board[ai] = "O"

    if win("O"):
        print_board(); print("AI Wins"); break