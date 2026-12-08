import fileinput
import re

instructions = {}
lines = []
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
    lines.append((name, value))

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

import z3

V = {}
def v(name):
    if name not in V:
        V[name] = (z3.Real(name + '_x'), z3.Real(name + '_y'))
    return V[name]

s = z3.Solver()
for name, value in lines:
    x, y = v(name)
    if value[0] == 'at':
        s.add(x == value[1][0], y == value[1][1])
    elif value[0] == 'from':
        px, py = v(value[1])
        dx, dy = value[2]
        s.add(x == px + dx, y == py + dy)
    else:
        x0, y0 = v(value[1])
        x1, y1 = v(value[2])
        s.add(x == (x0 + x1) / 2, y == (y0 + y1) / 2)

assert s.check() == z3.sat
m = s.model()
x, y = v('X')
print('%s,%s' % (m.eval(x), m.eval(y)))
