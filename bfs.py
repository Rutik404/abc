from collections import deque

# input graph
g = {}
e = int(input("Enter number of edges: "))
for _ in range(e):
    u, v = input("Enter edge (u v): ").split()
    g.setdefault(u, []).append(v)
    g.setdefault(v, []).append(u)   # remove if graph is directed

start = input("Enter source: ")
goal = input("Enter destination: ")

# BFS shortest path
q = deque([[start]])
visited = set([start])

while q:
    path = q.popleft()
    node = path[-1]

    if node == goal:
        print("Shortest path:", " -> ".join(path))
        break

    for nei in g.get(node, []):
        if nei not in visited:
            visited.add(nei)
            q.append(path + [nei])
else:
    print("No path found")