maze = [
    ["S", ".", ".", "#"],
    [".", "#", ".", "."],
    [".", ".", "#", "#"],
    ["#", ".", ".", "G"]
]
rows, cols = len(maze), len(maze[0])
visited = set()                    # Cells already explored
path = []                          # Current route, including backtracking
 
def dfs(row, col):
    if not (0 <= row < rows and 0 <= col < cols):
        return False               # Outside maze
    if maze[row][col] == "#" or (row, col) in visited:
        return False               # Wall or already explored
 
    visited.add((row, col))
    path.append((row, col))
    print("Visiting:", (row, col))
    if maze[row][col] == "G":
        return True                # Goal reached
 
    for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        if dfs(row + dr, col + dc):
            return True            # Keep successful route
 
    print("Backtracking from:", (row, col))
    path.pop()                      # Remove unsuccessful cell from route
    return False
 
if dfs(0, 0):
    print("Path found:", path)
    print("Total moves:", len(path) - 1)
    for row, col in path:
        if maze[row][col] == ".":
            maze[row][col] = "*"
    print("Final maze:")
    for row in maze:
        print(" ".join(row))
else:
    print("No path found.")