from itertools import product
import fileinput

def press(value, button):
    if button == 'bksp':
        return int(str(value)[:-1] or '0')
    if button == 'oct':
        return int(oct(value)[2:])
    if '->' in button:
        a, b = button.split('->')
        return int(str(value).replace(a, b))
    if '/' in button:
        return value // int(button[1:])
    if '*' in button:
        return value * int(button[1:])
    return int(str(value) + button)

buttons = ''.join(fileinput.input()).split()
buttons = [b[1:-1] for b in buttons]

values = []
for bs in product(buttons, repeat=3):
    value = 0
    for b in bs:
        value = press(value, b)
    values.append(value)
print(sum(set(values)))

Q = [0]
seen = set(Q)
while Q:
    value = Q.pop()
    for b in buttons:
        v = press(value, b)
        if v < 10000 and v not in seen:
            Q.append(v)
            seen.add(v)
print(sum(set(seen)))
