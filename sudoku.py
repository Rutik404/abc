# Sudoku Solver (CSP)

grid = []

print("Enter Sudoku (use 0 for empty cells):")
for _ in range(9):
    grid.append(list(map(int, input().split())))

def valid(r, c, num):
    # row & column check
    for i in range(9):
        if grid[r][i] == num or grid[i][c] == num:
            return False

    # 3x3 box check
    sr, sc = 3*(r//3), 3*(c//3)
    for i in range(sr, sr+3):
        for j in range(sc, sc+3):
            if grid[i][j] == num:
                return False
    return True

def solve():
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                for num in range(1,10):
                    if valid(r,c,num):
                        grid[r][c] = num
                        if solve():
                            return True
                        grid[r][c] = 0
                return False
    return True

solve()

print("\nSolved Sudoku:")
for row in grid:
    print(*row)