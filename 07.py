import fileinput
import re

instructions = {}
for line in fileinput.input():
    tokens = line.rstrip().split()
    numbers = tuple(map(int, re.findall(r'-?\d+', line)))
    name = tokens[0]
    if 'at' in tokens:
        value = ('at', numbers)
    elif 'from' in tokens:
        value = ('from', tokens[-1], numbers)
    else:
        value = ('between', tokens[-3], tokens[-1])
    instructions[name] = value

def get(name):
    value = instructions[name]
    if value[0] == 'at':
        return value[1]
    elif value[0] == 'from':
        x, y = get(value[1])
        dx, dy = value[2]
        return (x + dx, y + dy)
    else:
        x0, y0 = get(value[1])
        x1, y1 = get(value[2])
        return ((x0 + x1) // 2, (y0 + y1) // 2)

print(','.join(map(str, get('SHOVEL'))))
