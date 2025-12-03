import os

dir_path = os.path.dirname(os.path.realpath(__file__))

# Part 1
with open(dir_path + "/input.txt") as file:
    banks = [line.rstrip() for line in file]

total_joltage = 0
for bank in banks:
    # Find index of largest number
    first_indx = None
    for i in range(9, 0, -1):
        first_indx = bank[:-1].find(str(i))
        if first_indx != -1:
            first_digit = bank[:-1][first_indx]
            break

    second_indx = None
    for i in range(9, 0, -1):
        second_indx = bank[first_indx + 1 :].find(str(i))
        if second_indx != -1:
            second_digit = bank[first_indx + 1 :][second_indx]
            break

    max_joltage = int(first_digit + second_digit)

    total_joltage += max_joltage

print(f"{total_joltage=}")
