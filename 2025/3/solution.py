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

# Part 2
total_joltage = 0
for bank in banks:
    indxs = []
    digits = []
    # Find index of largest number
    first_indx = None
    for i in range(9, 0, -1):
        first_indx = bank[:-12].find(str(i))
        if first_indx != -1:
            indxs.append(first_indx)
            digits.append(bank[:-12][first_indx])
            break

    for j in range(1, 12):
        prev_indx = indxs[-1]
        for i in range(9, 0, -1):
            if j == 11:
                next_indx = bank[prev_indx + 1 :].find(str(i))
            else:
                next_indx = bank[prev_indx + 1 : (-11 + j)].find(str(i))
            if next_indx != -1:
                new_indx = next_indx + prev_indx + 1
                indxs.append(new_indx)
                digits.append(bank[new_indx])
                break

    max_joltage = int("".join(digits))

    total_joltage += max_joltage

print(f"{total_joltage=}")
