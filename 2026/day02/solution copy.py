with open("input.txt") as file:
    input = file.read().strip()

waypoint = "roygbv" * len(input)
pointer_input = 0
steps = 0

for i in range(len(waypoint)):
    if pointer_input >= len(input):
        break
    if waypoint[i] == input[pointer_input] and i != 0:
        pointer_input += 1
    steps += 1

print(steps - 1)
