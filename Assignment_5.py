from collections import deque
 
grid = [
    ["S", ".", "#", "."],
    [".", ".", "#", "."],
    ["#", ".", ".", "."],
    [".", "#", ".", "G"]
]
start, goal = (0, 0), (3, 3)
queue = deque([[start]])           # Queue of possible paths
visited = {start}                  # Already discovered locations
moves = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # R, D, L, U
solution = None
 
while queue:
    path = queue.popleft()         # Take oldest path
    row, col = path[-1]            # Last cell of that path
    if (row, col) == goal:
        solution = path
        break
    for dr, dc in moves:
        nr, nc = row + dr, col + dc
        if 0 <= nr < 4 and 0 <= nc < 4:  # Inside map
            if grid[nr][nc] != "#" and (nr, nc) not in visited:
                visited.add((nr, nc))
                queue.append(path + [(nr, nc)])
 
if solution is not None:
    print("Shortest path:", solution)
    print("Total moves:", len(solution) - 1)
    for r, c in solution:
        if grid[r][c] == ".":
            grid[r][c] = "*"       # Mark path without changing S/G
    print("Path on grid:")
    for row in grid:
        print(" ".join(row))
else:
    print("No path found.")