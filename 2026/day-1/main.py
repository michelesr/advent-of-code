from collections import Counter
from os import getenv

with open(getenv("AOC_INPUT", "example_input.txt"), "r") as f:
    nums = [int(line) for line in f]

sorted_nums = [pair[0] for pair in sorted(
    Counter(nums).items(), key=lambda x: x[1], reverse=True
)]

print(sorted_nums[0] * sorted_nums[1] * sorted_nums[2])
print(sorted_nums[-1] * sorted_nums[-2] * sorted_nums[-3])
