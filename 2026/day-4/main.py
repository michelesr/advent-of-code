from itertools import combinations
from os import getenv

with open(getenv("AOC_INPUT", "example_input.txt"), "r") as f:
    codes = [line.strip() for line in f]

def matches(a: str, b: str) -> bool:
    a = a[:len(b)]
    for x, y in zip(a, b):
        if x == '?' or y == '?':
            continue
        if x != y:
            return False
    return True

def scan(code: str, window_length: int) -> bool:
    chunks = [code[i: i + window_length] for i in range(0, len(code), window_length)]
    for a, b in combinations(chunks, 2):
        if not matches(a, b):
            return False
    return True

def run(codes):
    res = 0
    for code in codes:
        min_length = max(1, len(set(code.replace('?', ''))))
        for i in range(min_length, len(code) + 1):
            if scan(code, i):
                res += i
                break
    return res

print(run(codes))
print(run([''.join(codes)]))
