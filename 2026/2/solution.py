import os
from collections import Counter
from itertools import cycle

dir_path = os.path.dirname(os.path.realpath(__file__))

# Part 1
with open(dir_path + "/input.txt") as file:
    program = next(line.strip() for line in file)

road = cycle(["o", "y", "g", "b", "v", "r"])

count = 0
for c in program:
    for r in road:
        count += 1
        if c == r:
            break

print(count)

# Part 2
counted = Counter(program)

new_program = "".join(c * counted[c] for c in "rvbgyo")

road = cycle(["o", "y", "g", "b", "v", "r"])

count = 0
for c in new_program:
    for r in road:
        count += 1
        if c == r:
            break

print(count)
