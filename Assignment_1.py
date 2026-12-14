rooms = {"A": "Dirty", "B": "Dirty"} # Environment conditions
location = "A" # Agent starts in Room A
cleaned = 0 # Number of cleaning actions
# Observe and act four times
for step in range(1, 5):
    status = rooms[location] # Sense the current room
    if status == "Dirty": # Condition-action rule 1
        action = "SUCK"
        rooms[location] = "Clean" # Cleaning changes environment
        cleaned += 1
    elif location == "A": # Condition-action rule 2
        action = "RIGHT"
        location = "B"
    else: # Condition-action rule 3
        action = "LEFT"
        location = "A"
    print("Step", step, "- Action:", action)
print("Final rooms:", rooms)
print("Rooms cleaned:", cleaned)