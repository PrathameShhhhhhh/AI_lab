from collections import deque
 
pegs = ["A", "B", "C"]
start = ((3, 2, 1), (), ())        # All disks on A; last item is top
goal = ((), (), (3, 2, 1))         # All disks must reach C
queue = deque([(start, [])])       # (arrangement, moves to reach it)
visited = {start}                  # Do not explore states twice

while queue:
    state, path = queue.popleft()   # Explore oldest state first
    if state == goal:
        print("Solution Found!")
        for number, move in enumerate(path, 1):
            print("Step", number, ":", move)
        print("Total Moves:", len(path))
        break
 
    for source in range(3):        # Try each source rod
        if not state[source]:
            continue               # Cannot move from an empty rod
        for target in range(3):    # Try each destination rod
            if source == target:
                continue
            disk = state[source][-1]  # The top disk
            if state[target] and state[target][-1] < disk:
                continue           # Cannot put larger on smaller
            
            new_state = [list(rod) for rod in state]
            
            new_state[source].pop()       # Lift disk
            new_state[target].append(disk)  # Place disk
            
            new_state = tuple(tuple(rod) for rod in new_state)
            if new_state not in visited:
                visited.add(new_state)
                move = f"Move disk {disk} from {pegs[source]} to {pegs[target]}"
                queue.append((new_state, path + [move]))