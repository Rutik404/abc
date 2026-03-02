# Iterative Deepening Depth First Search

tree = {}
n = int(input("Enter number of edges: "))

for _ in range(n):
    u, v = input("Enter edge (parent child): ").split()
    tree.setdefault(u, []).append(v)

start = input("Enter start node: ")
goal = input("Enter goal node: ")

def DLS(node, goal, limit):
    if node == goal:
        return True
    if limit == 0:
        return False

    for child in tree.get(node, []):
        if DLS(child, goal, limit - 1):
            return True
    return False

# IDDFS
depth = 0
while True:
    if DLS(start, goal, depth):
        print("Goal found at depth:", depth)
        break
    depth += 1