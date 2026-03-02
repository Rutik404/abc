from heapq import heappush, heappop

goal = (1,2,3,4,5,6,7,8,0)

# heuristic: misplaced tiles
def h(state):
    return sum(1 for i in range(9)
               if state[i] != 0 and state[i] != goal[i])

def neighbors(state):
    moves = []
    i = state.index(0)
    r, c = divmod(i,3)

    dirs = [(-1,0),(1,0),(0,-1),(0,1)]
    for dr, dc in dirs:
        nr, nc = r+dr, c+dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            ni = nr*3 + nc
            lst = list(state)
            lst[i], lst[ni] = lst[ni], lst[i]
            moves.append(tuple(lst))
    return moves

# input initial state
print("Enter initial state (0 for blank):")
start = tuple(map(int, input().split()))

pq = []
heappush(pq, (h(start), 0, start, [start]))
visited = set()

while pq:
    f, g, state, path = heappop(pq)

    if state == goal:
        print("\nSolution steps:")
        for p in path:
            for i in range(0,9,3):
                print(p[i:i+3])
            print()
        break

    visited.add(state)

    for nxt in neighbors(state):
        if nxt not in visited:
            heappush(pq,
                (g+1+h(nxt), g+1, nxt, path+[nxt]))