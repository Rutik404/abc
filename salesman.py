import random

n = int(input("Enter number of cities: "))

print("Enter cost matrix:")
cost = [list(map(int, input().split())) for _ in range(n)]

# total tour cost
def tour_cost(path):
    c = 0
    for i in range(n-1):
        c += cost[path[i]][path[i+1]]
    c += cost[path[-1]][path[0]]
    return c

# generate neighbour by swapping cities
def neighbour(path):
    a, b = random.sample(range(n), 2)
    new = path[:]
    new[a], new[b] = new[b], new[a]
    return new

# Hill Climbing
path = list(range(n))
random.shuffle(path)

while True:
    current_cost = tour_cost(path)
    best = path

    for _ in range(100):
        new_path = neighbour(path)
        if tour_cost(new_path) < current_cost:
            best = new_path
            current_cost = tour_cost(new_path)

    if best == path:
        break
    path = best

print("Best tour:", path)
print("Minimum cost:", tour_cost(path))