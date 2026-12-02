import fileinput

program = ['roygbv'.index(c) for c in ''.join(fileinput.input()).strip()]

def part1(program):
    i = dist = 0
    for p in program:
        dist += (p - i) % 6 or 6
        i = p
    return dist

print(part1(program))

def part2(program):
    i = dist = 0
    left = list(program)
    for _ in program:
        d, p = max(((p - i) % 6 or 6, p) for p in set(left))
        dist += d
        i = p
        left.remove(p)
    return dist

print(part2(program))
