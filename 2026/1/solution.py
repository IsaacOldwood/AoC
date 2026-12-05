import os
from collections import Counter

dir_path = os.path.dirname(os.path.realpath(__file__))

# Part 1
with open(dir_path + "/input.txt") as file:
    ids = [int(line.strip()) for line in file]

counter = Counter(ids)
most_common = counter.most_common(3)
first = most_common[0][0]
second = most_common[1][0]
third = most_common[2][0]

print(first * second * third)

# Part 2
least_common = counter.most_common()[-3:]
least_first = least_common[0][0]
least_second = least_common[1][0]
least_third = least_common[2][0]

print(least_first * least_second * least_third)
