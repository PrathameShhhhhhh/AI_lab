# The actual world (known to the environment, not initially to the agent)
world = [
["S", ".", ".", "#"],
[".", "#", ".", "."],
[".", ".", "#", "#"],
["#", ".", ".", "G"]
]
start, goal = (0, 0), (3, 3)
position = start # Current position (internal state)
visited = {start} # Remember places already visited
known = {start: "Free"} # Remember sensed free/blocked cells
route = [start] # Stack for moving and backtracking
moves = [(0, 1), (1, 0), (0, -1), (-1, 0)] # Right, Down, Left, Up
while route:
    if position == goal: # Stop when the goal is reached
        print("Goal reached!")
        break
    next_position = None
    for dr, dc in moves: # Sense neighboring cells
        nr, nc = position[0] + dr, position[1] + dc
        if not (0 <= nr < 4 and 0 <= nc < 4):
            continue # Outside the grid
        neighbor = (nr, nc)
        if neighbor not in known: # Update the agent's internal map
            known[neighbor] = "Blocked" if world[nr][nc] == "#" else "Free"
        if known[neighbor] == "Free" and neighbor not in visited:
            next_position = neighbor
            break # Choose the first valid unvisited cell
    if next_position is not None:
        position = next_position # Move to the chosen cell
        visited.add(position) # Update internal memory
        route.append(position)
        print("Move to:", position)
    elif len(route) > 1:
        route.pop() # A dead end: backtrack one cell
        position = route[-1]
        print("Backtrack to:", position)
    else:
        print("Goal cannot be reached.")
        break
if position == goal:
    print("Final path:", route)
    print("Total moves in final path:", len(route) - 1)
print("Known blocked cells:", sorted(p for p in known if known[p] == "Blocked"))