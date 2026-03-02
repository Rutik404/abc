from collections import deque
from heapq import heappush, heappop

# maze input
r, c = map(int, input("Enter rows cols: ").split())
maze = [list(input().split()) for _ in range(r)]

start = tuple(map(int, input("Start (r c): ").split()))
goal = tuple(map(int, input("Goal (r c): ").split()))

dirs = [(1,0),(-1,0),(0,1),(0,-1)]

def valid(x,y):
    return 0<=x<r and 0<=y<c and maze[x][y]!="1"

# ---------- BFS ----------
def bfs():
    q = deque([(start,[start])])
    vis=set([start])
    while q:
        (x,y),path=q.popleft()
        if (x,y)==goal: return path
        for dx,dy in dirs:
            nx,ny=x+dx,y+dy
            if valid(nx,ny) and (nx,ny) not in vis:
                vis.add((nx,ny))
                q.append(((nx,ny),path+[(nx,ny)]))

# ---------- DFS ----------
def dfs():
    stack=[(start,[start])]
    vis=set()
    while stack:
        (x,y),path=stack.pop()
        if (x,y)==goal: return path
        if (x,y) in vis: continue
        vis.add((x,y))
        for dx,dy in dirs:
            nx,ny=x+dx,y+dy
            if valid(nx,ny):
                stack.append(((nx,ny),path+[(nx,ny)]))

# ---------- UCS ----------
def ucs():
    pq=[(0,start,[start])]
    vis={}
    while pq:
        cost,(x,y),path=heappop(pq)
        if (x,y)==goal: return path,cost
        if (x,y) in vis and vis[(x,y)]<=cost:
            continue
        vis[(x,y)]=cost
        for dx,dy in dirs:
            nx,ny=x+dx,y+dy
            if valid(nx,ny):
                heappush(pq,(cost+1,(nx,ny),path+[(nx,ny)]))

# choose method
ch=input("Choose bfs / dfs / ucs: ").lower()

if ch=="bfs":
    print("Path:", bfs())
elif ch=="dfs":
    print("Path:", dfs())
elif ch=="ucs":
    p,c=ucs()
    print("Path:", p)
    print("Cost:", c)
else:
    print("Invalid choice")