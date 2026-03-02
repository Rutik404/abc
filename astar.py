from heapq import heappush, heappop

# graph input
g = {}
e = int(input("Enter number of edges: "))

for _ in range(e):
    u, v, w = input("Enter edge (u v cost): ").split()
    w = float(w)
    g.setdefault(u, []).append((v, w))
    g.setdefault(v, []).append((u, w))   # remove if directed

# heuristic input
h = {}
print("Enter heuristic values (node value), blank to stop:")
while True:
    line = input()
    if not line:
        break
    n, val = line.split()
    h[n] = float(val)

start = input("Enter start node: ")
goal = input("Enter goal node: ")

# A* Search
pq = [(h.get(start,0), 0, start, [start])]
visited = {}

while pq:
    f, cost, node, path = heappop(pq)

    if node == goal:
        print("Optimal path:", " -> ".join(path))
        print("Total cost:", cost)
        break

    if node in visited and visited[node] <= cost:
        continue

    visited[node] = cost

    for nei, w in g.get(node, []):
        g_cost = cost + w
        f_cost = g_cost + h.get(nei,0)
        heappush(pq, (f_cost, g_cost, nei, path+[nei]))
else:
    print("No path found")