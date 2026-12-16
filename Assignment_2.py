
world = [
    ["S", ".", ".", "#"],
    [".", "#", ".", "."],
    [".", ".", "#", "#"],
    ["#", ".", ".", "G"]
]

position = (0, 0)
goal = (3, 3)

visited = {position}
known = {position: "Free"}
route = [position]

moves = [(0, 1), (1, 0), (0, -1), (-1, 0)]

while route:
    if position == goal:
        print("Goal reached!")
        break

    found = False

    for dr, dc in moves:
        r = position[0] + dr
        c = position[1] + dc

        if 0 <= r < 4 and 0 <= c < 4:
            cell = (r, c)

            if cell not in known:
                known[cell] = "Blocked" if world[r][c] == "#" else "Free"

            if known[cell] == "Free" and cell not in visited:
                position = cell
                visited.add(cell)
                route.append(cell)
                print("Move to:", cell)
                found = True
                break

    if not found:
        if len(route) > 1:
            route.pop()
            position = route[-1]
            print("Backtrack to:", position)
        else:
            print("Goal cannot be reached.")
            break

if position == goal:
    print("Final path:", route)
    print("Total moves in final path:", len(route) - 1)

print("Known blocked cells:", sorted(p for p in known if known[p] == "Blocked"))
