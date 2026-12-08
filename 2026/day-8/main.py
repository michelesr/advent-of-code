import math
from os import getenv

with open(getenv("AOC_INPUT", "example_input.txt")) as f:
    lines = [line.strip() for line in f]


def get_char_at(seed: str, pos: int) -> str:
    s_len = len(seed)

    while pos > s_len:
        # We need the smallest integer N >= 1 such that:
        # s_len + N * (N + 1) // 2 >= pos
        # Let target = pos - s_len. Then N^2 + N - 2*target >= 0.
        # Positive root is (-1 + sqrt(1 + 8*target)) / 2.
        target = pos - s_len

        # Exact integer square root avoids float precision issues
        n = (math.isqrt(8 * target - 7) + 1) // 2

        # Length of the string right before step N
        prev_len = s_len + (n - 1) * n // 2

        # 1-based offset within the newly appended block of step N
        offset = pos - prev_len

        # Map back to the source position before step N (reversed slice N..2N-1)
        pos = 2 * n - offset

    return seed[pos - 1]


s: str = lines[0].split(": ")[1]
pw_start = int(lines[1].split(": ")[1])
pw_len = int(lines[2].split(": ")[1])

print("".join(get_char_at(s, pw_start + i) for i in range(pw_len)))
pw_start += 10**14
print("".join(get_char_at(s, pw_start + i) for i in range(pw_len)))
