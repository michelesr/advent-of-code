from os import getenv

with open(getenv("AOC_INPUT", "example_input.txt")) as f:
    lines = [line.strip() for line in f]

s: str = lines[0].split(': ')[1]
pw_start = int(lines[1].split(': ')[1])
pw_len = int(lines[2].split(': ')[1])

min_length = pw_start + pw_len

n = 0
while len(s) < min_length:
    s += s[n:n + n + 1][::-1]
    n += 1

print(s[pw_start - 1: pw_start + pw_len - 1])
