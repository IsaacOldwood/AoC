import os

dir_path = os.path.dirname(os.path.realpath(__file__))

# Part 1
with open(dir_path + "/input.txt") as file:
    instructions = [line.rstrip() for line in file]

instruction_map = {"L": lambda x: x - 1, "R": lambda x: x + 1}

password = 0
dial = 50
for inst in instructions:
    direction = inst[0]
    count = int(inst[1:])

    for _ in range(0, count):
        new_dial = instruction_map[direction](dial)
        if new_dial == -1:
            dial = 99
            continue
        elif new_dial == 100:
            dial = 0
            continue

        dial = new_dial

    if dial == 0:
        password += 1

print(password)

# Part 2

password = 0
dial = 50
for inst in instructions:
    direction = inst[0]
    count = int(inst[1:])

    for _ in range(0, count):
        new_dial = instruction_map[direction](dial)
        if new_dial == -1:
            dial = 99
        elif new_dial == 100:
            dial = 0
        else:
            dial = new_dial

        if dial == 0:
            password += 1


print(password)
