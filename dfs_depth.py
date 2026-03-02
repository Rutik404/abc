# Depth Limited Search

tree = {}
n = int(input("Enter number of edges: "))

for _ in range(n):
    u, v = input("Enter edge (parent child): ").split()
    tree.setdefault(u, []).append(v)

start = input("Enter start node: ")
goal = input("Enter target node: ")
limit = int(input("Enter depth limit: "))

def DLS(node, depth):
    if node == goal:
        return True
    if depth == limit:
        return False

    for child in tree.get(node, []):
        if DLS(child, depth + 1):
            return True
    return False

if DLS(start, 0):
    print("Target found within depth limit")
else:
    print("Target not found within depth limit")