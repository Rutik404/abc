n = int(input("Enter value of N: "))

board = [-1] * n   # index = column, value = row

def safe(col, row):
    for c in range(col):
        r = board[c]
        if r == row or abs(r - row) == abs(c - col):
            return False
    return True

def solve(col):
    if col == n:
        return True

    for row in range(n):
        if safe(col, row):
            board[col] = row
            if solve(col + 1):
                return True
            board[col] = -1
    return False

if solve(0):
    print("\nSolution:")
    for r in range(n):
        for c in range(n):
            print("Q" if board[c]==r else ".", end=" ")
        print()
else:
    print("No solution")