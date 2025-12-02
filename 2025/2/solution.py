import os

dir_path = os.path.dirname(os.path.realpath(__file__))

# Part 1
with open(dir_path + "/input.txt") as file:
    id_ranges = next(file).split(",")

id_ranges = [(int(s.split("-")[0]), int(s.split("-")[1])) for s in id_ranges]

invalid_total = 0
for start_id, end_id in id_ranges:
    for i in range(start_id, end_id + 1):
        id_str = str(i)

        if len(id_str) % 2 != 0:
            continue

        start_str = id_str[: len(id_str) // 2]
        end_str = id_str[len(id_str) // 2 :]

        if start_str != end_str:
            continue

        invalid_total += i

print(f"{invalid_total=}")

# Part 2
invalid_total = 0
for start_id, end_id in id_ranges:
    for i in range(start_id, end_id + 1):
        id_str = str(i)

        for j in range(1, (len(id_str) // 2) + 1):
            substr = id_str[:j]
            new_str = substr * (len(id_str) // j)
            if new_str != id_str:
                continue
            else:
                invalid_total += i
                break

print(f"{invalid_total=}")
