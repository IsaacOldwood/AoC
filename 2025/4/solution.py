import os

dir_path = os.path.dirname(os.path.realpath(__file__))

# Part 1
with open(dir_path + "/input.txt") as file:
    rows = [line.rstrip() for line in file]

grid = [list(r) for r in rows]

access_rolls = 0
for i in range(0, len(rows)):
    for j in range(0, len(rows[0])):
        pos = rows[i][j]
        if pos == ".":
            continue

        if i == 0:
            upper_3 = 0
        else:
            upper_3 = sum([r == "@" for r in rows[i - 1][max(0, j - 1) : j + 2]])

        if i == (len(rows) - 1):
            lower_3 = 0
        else:
            lower_3 = sum([r == "@" for r in rows[i + 1][max(0, j - 1) : j + 2]])

        if j == 0:
            left_roll = 0
        else:
            left_roll = int(rows[i][j - 1] == "@")

        if j == (len(rows) - 1):
            right_roll = 0
        else:
            right_roll = int(rows[i][j + 1] == "@")

        if upper_3 + lower_3 + left_roll + right_roll >= 4:
            continue

        access_rolls += 1

print(access_rolls)

# Part 2
total_rolls = 0
while access_rolls > 0:
    access_rolls = 0
    removed_rolls = []
    for i in range(0, len(grid)):
        for j in range(0, len(grid[0])):
            pos = grid[i][j]
            if pos == ".":
                continue

            if i == 0:
                upper_3 = 0
            else:
                upper_3 = sum([r == "@" for r in grid[i - 1][max(0, j - 1) : j + 2]])

            if i == (len(grid) - 1):
                lower_3 = 0
            else:
                lower_3 = sum([r == "@" for r in grid[i + 1][max(0, j - 1) : j + 2]])

            if j == 0:
                left_roll = 0
            else:
                left_roll = int(grid[i][j - 1] == "@")

            if j == (len(grid) - 1):
                right_roll = 0
            else:
                right_roll = int(grid[i][j + 1] == "@")

            if upper_3 + lower_3 + left_roll + right_roll >= 4:
                continue

            removed_rolls.append((i, j))
            access_rolls += 1

    for r in removed_rolls:
        grid[r[0]][r[1]] = "."

    total_rolls += access_rolls

print(total_rolls)
