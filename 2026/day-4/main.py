import re
from collections import deque
from os import getenv

with open(getenv("AOC_INPUT", "example_input.txt"), "r") as f:
    codes = [line.strip() for line in f]

def run(codes):
    res = 0
    for code in codes:
        print(code)
        if code[0] == '?':
            queue = deque([color for color in 'roygbv'])
        else:
            queue = deque([code[0]])
        expr = re.compile(code.replace('?', '.'))
        while queue:
            text = queue.popleft()
            l = len(text)
            candidate = ''.join(text)
            candidate *= len(code) // len(candidate)
            remainder = len(code) % len(candidate)
            if remainder > 0:
                candidate += candidate[0:remainder]
            if re.match(expr, candidate):
                res += l
                break
            next = code[len(text)]
            if next == '?':
                for color in 'roygbv':
                    queue.append(text + color)
            else:
                queue.append(text + next)
    return res

print(run(codes))
