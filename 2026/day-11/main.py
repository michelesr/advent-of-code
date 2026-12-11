from os import getenv

with open(getenv("AOC_INPUT", "example_input.txt")) as f:
    lines = [line.strip().split(' ') for line in f]

def parse_condition(acc: int, instruction: list) -> bool:
    if not 'if' in instruction:
        return True
    if '<' in instruction:
        i = instruction.index('<')
        return acc < int(instruction[i + 1])
    if '>' in instruction:
        i = instruction.index('>')
        return acc > int(instruction[i + 1])
    raise ValueError("Invalid condition")

def run_instruction(acc: int, instruction: list) -> int:
    if not parse_condition(acc, instruction):
        return acc
    if '+' in instruction:
        i = instruction.index('+')
        try:
            return acc + int(instruction[i + 1])
        except ValueError:
            return acc + int(instruction[i - 1])
    if '-' in instruction:
        i = instruction.index('-')
        try:
            return acc - int(instruction[i + 1])
        except ValueError:
            return int(instruction[i - 1]) - acc
    raise ValueError("Invalid instruction")


def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    valid = [iv for iv in intervals if iv[0] <= iv[1]]
    if not valid:
        return []
    valid.sort()
    merged = [valid[0]]
    for lo, hi in valid[1:]:
        prev_lo, prev_hi = merged[-1]
        if lo <= prev_hi + 1:
            merged[-1] = (prev_lo, max(prev_hi, hi))
        else:
            merged.append((lo, hi))
    return merged


def filter_condition(lo: int, hi: int, instruction: list[str], want_true: bool) -> tuple[int, int]:
    if 'if' not in instruction:
        return (lo, hi) if want_true else (1, 0)  # (1, 0) is an empty interval

    if '<' in instruction:
        y = int(instruction[instruction.index('<') + 1])
        return (lo, min(hi, y - 1)) if want_true else (max(lo, y), hi)

    if '>' in instruction:
        y = int(instruction[instruction.index('>') + 1])
        return (max(lo, y + 1), hi) if want_true else (lo, min(hi, y))

    raise ValueError("Invalid condition")


def invert_interval(lo: int, hi: int, instruction: list[str]) -> tuple[int, int]:
    if '+' in instruction:
        x = int(instruction[instruction.index('+') + 1])
        return (lo - x, hi - x)
    if '-' in instruction:
        x = int(instruction[instruction.index('-') - 1])
        return (x - hi, x - lo)
    raise ValueError("Invalid instruction")

acc = 2026
for instruction in lines:
    acc = run_instruction(acc, instruction)
print(acc)

intervals = [(2026, 2026)]

for instruction in reversed(lines):
    next_intervals = []
    for lo, hi in intervals:
        # Branch 1: 'if' condition was False (acc passed through unchanged)
        if 'if' in instruction:
            next_intervals.append(filter_condition(lo, hi, instruction, want_true=False))

        # Branch 2: 'if' condition was True (or unconditional)
        p_lo, p_hi = invert_interval(lo, hi, instruction)
        next_intervals.append(filter_condition(p_lo, p_hi, instruction, want_true=True))

    intervals = merge_intervals(next_intervals)

total_locations = sum(hi - lo + 1 for lo, hi in intervals)
print(total_locations)
