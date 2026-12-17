with open("input.txt") as file:
    input = file.read().strip()

waypoint = "roygbv"
total_steps = 0

total_steps = 6 if input[0] == "r" else waypoint.find(input[0])

for i in range(1, len(input)):
    if input[i] == input[i - 1]:
        total_steps += 6
    else:
        step = waypoint.find(input[i]) - waypoint.find(input[i - 1])
        if step < 0:
            step = 6 + step
        total_steps += step

print(total_steps)
