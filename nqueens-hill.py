import random

n = int(input("Enter value of N: "))

# random initial state
board = [random.randint(0, n-1) for _ in range(n)]

def conflicts(b):
    c = 0
    for i in range(n):
        for j in range(i+1, n):
            if b[i] == b[j] or abs(b[i]-b[j]) == abs(i-j):
                c += 1
    return c

def hill_climb(board):
    while True:
        current = conflicts(board)
        best = board[:]
        best_cost = current

        for col in range(n):
            for row in range(n):
                if row != board[col]:
                    temp = board[:]
                    temp[col] = row
                    cost = conflicts(temp)

                    if cost < best_cost:
                        best = temp
                        best_cost = cost

        if best_cost >= current:
            return board
        board = best

solution = hill_climb(board)

print("Queen positions:", solution)
print("Conflicts:", conflicts(solution))