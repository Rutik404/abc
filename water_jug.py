from collections import deque

cap1 = int(input("Enter capacity of Jug1: "))
cap2 = int(input("Enter capacity of Jug2: "))
target = int(input("Enter target amount: "))

visited = set()
q = deque([((0,0), [])])

while q:
    (x, y), path = q.popleft()

    if (x, y) in visited:
        continue
    visited.add((x, y))

    path = path + [(x, y)]

    if x == target or y == target:
        print("Solution steps:")
        for p in path:
            print(p)
        break

    next_states = [
        (cap1, y),      # fill jug1
        (x, cap2),      # fill jug2
        (0, y),         # empty jug1
        (x, 0),         # empty jug2
        (x - min(x, cap2-y), y + min(x, cap2-y)),  # pour 1→2
        (x + min(y, cap1-x), y - min(y, cap1-x))   # pour 2→1
    ]

    for state in next_states:
        if state not in visited:
            q.append((state, path))
else:
    print("No solution possible")