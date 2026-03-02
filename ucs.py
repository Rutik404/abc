from heapq import heappush, heappop

# graph input
g = {}
e = int(input("Enter number of edges: "))

for _ in range(e):
    u, v, w = input("Enter edge (u v cost): ").split()
    w = float(w)
    g.setdefault(u, []).append((v, w))
    g.setdefault(v, []).append((u, w))   # remove if directed

start = input("Enter source: ")
goal = input("Enter destination: ")

# UCS
pq = [(0, start, [start])]
visited = {}

while pq:
    cost, node, path = heappop(pq)

    if node == goal:
        print("Least cost path:", " -> ".join(path))
        print("Total cost:", cost)
        break

    if node in visited and visited[node] <= cost:
        continue

    visited[node] = cost

    for nei, w in g.get(node, []):
        heappush(pq, (cost + w, nei, path + [nei]))
else:
    print("No path found")