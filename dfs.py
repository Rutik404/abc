# DFS with cycle detection

g = {}
e = int(input("Enter number of edges: "))

for _ in range(e):
    u, v = input("Enter edge (u v): ").split()
    g.setdefault(u, []).append(v)
    g.setdefault(v, []).append(u)   # remove for directed graph

start = input("Enter starting node: ")

visited = set()
cycle = False

def dfs(node, parent):
    global cycle
    visited.add(node)
    print(node, end=" ")

    for nei in g.get(node, []):
        if nei not in visited:
            dfs(nei, node)
        elif nei != parent:
            cycle = True

dfs(start, None)

print("\nCycle detected" if cycle else "\nNo cycle detected")