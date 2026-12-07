from os import getenv

with open(getenv("AOC_INPUT", "example_input.txt"), "r") as f:
    lines = [line.strip() for line in f]

located_items = {}
from_items = {}
between_items = {}

for line in lines:
    if 'at' in line:
        name, raw_pos = line.split(' is at ')
        pos = tuple(int(x) for x in raw_pos.split(','))
        located_items[name] = pos
    elif 'from' in line:
        chunks = line.split(' ')
        name = chunks[0]
        raw_pos = chunks[2]
        pos = tuple(int(x) for x in raw_pos.split(','))
        neighbor = chunks[4]
        from_items[name] = (neighbor, pos)
    elif 'between' in line:
        chunks = line.split(' ')
        name = chunks[0]
        a = chunks[3]
        b = chunks[5]
        between_items[name] = (a, b)

def find(name):
    if name in located_items:
        return located_items[name]
    elif name in from_items:
        neighbor, pos = from_items[name]
        da, db = pos
        a, b = find(neighbor)
        na, nb = a + da, b + db
        located_items[name] = (na, nb)
        return (na, nb)
    elif name in between_items:
        a, b = between_items[name]
        aa, ab = find(a)
        ba, bb = find(b)
        assert (aa + ba) % 2 == 0 and (ab + bb) % 2 == 0
        na = (aa + ba) // 2
        nb = (ab + bb) // 2
        located_items[name] = (na, nb)
        return (na, nb)
    else:
        raise ValueError(f"Can't find {name}")

print(','.join(str(x) for x in find('SHOVEL')))
