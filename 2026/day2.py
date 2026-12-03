#read input
with open ("input.txt", "r") as file:
    data = file.read().strip()

#map colours to positions

 colours = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

#init the robot at red
current = 0
total_distance = 0

#process each colour instruction
for instruction in data:
    target = colours[instruction]
    distance = 0

    #move forward until the target is reached
    while True:
        current = (current + 1) % 6 #cycle through positions 0-5
        distance += 1 

        if current == target:
            break

    #add the distance to the total
    total_distance += distance

print(total_distance)