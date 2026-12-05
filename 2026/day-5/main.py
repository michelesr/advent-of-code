import re
from collections import deque
from os import getenv


def octal(n: int) -> int:
    return int(oct(n)[2:])


def bksp(n: int) -> int:
    s = str(n)[:-1]
    return (s and int(s)) or 0


def get_replacer(a: str, b: str):
    return lambda s: int(str(s).replace(a, b))


def get_multiplier(n: int):
    return lambda x: x * n


def get_divider(n: int):
    return lambda x: x // n


def get_appender(n: int):
    return lambda x: int(f"{x}{n}")


with open(getenv("AOC_INPUT", "example_input.txt"), "r") as f:
    raw_buttons = f.read().strip()

operations = []
for button in re.findall(r"\[[^ ]+\]", raw_buttons):
    button = button.replace("[", "").replace("]", "")
    # [oct]
    if "oct" in button:
        operations.append(octal)

    # [bksp]
    elif "bksp" in button:
        operations.append(bksp)

    # [A->B]
    elif "->" in button:
        a, b = button.split("->")
        operations.append(get_replacer(a, b))

    # [*A]
    elif "*" in button:
        n = int(button.replace("*", ""))
        operations.append(get_multiplier(n))

    # [/A]
    elif "/" in button:
        n = int(button.replace("/", ""))
        operations.append(get_divider(n))

    # [A]
    else:
        n = int(button)
        operations.append(get_appender(n))


def run_part_one():
    queue = deque([(0, 0)])
    visited = set()
    nums = set()
    while queue:
        current = queue.popleft()
        if current in visited:
            continue
        visited.add(current)
        current_value, button_presses = current
        if button_presses >= 3:
            continue

        for op in operations:
            next_value = op(current_value)
            nums.add(next_value)
            queue.append((next_value, button_presses + 1))
    return sum(nums)


def run_part_two():
    queue = deque([0])
    visited = set()
    nums = set()
    while queue:
        current = queue.popleft()
        if current in visited:
            continue
        visited.add(current)

        for op in operations:
            next_value = op(current)
            if len(str(next_value)) > 4:
                continue
            nums.add(next_value)
            queue.append(next_value)
    return sum(nums)


print(run_part_one())
print(run_part_two())
