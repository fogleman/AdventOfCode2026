from collections import defaultdict
import fileinput
import re

manual = defaultdict(set)
for line in fileinput.input():
    values = list(map(int, re.findall(r'\d+', line)))
    src, dsts = values[0], values[1:]
    for dst in dsts:
        manual[src].add(dst)
        manual[dst].add(src)

L = defaultdict(set)
for src in sorted(manual):
    dsts = manual[src]
    L[len(dsts)].add(src)

S = len(L[3]) // 4 + 2

def neighbors(p):
    result = set()
    x, y = p
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            if dx == 0 and dy == 0:
                continue
            if dx and dy:
                continue
            nx, ny = x + dx, y + dy
            if nx < 0 or ny < 0 or nx >= S or ny >= S:
                continue
            result.add((nx, ny))
    return result

G = {}
G[(0, 0)] = min(L[2])
G[(1, 0)] = min(manual[G[(0, 0)]])
G[(0, 1)] = max(manual[G[(0, 0)]])

def show(G):
    for y in range(S):
        for x in range(S):
            print(G.get((x, y), '?'), end='')
        print()
    print()

Q = set()
Q |= neighbors((0, 0))
Q |= neighbors((1, 0))
Q |= neighbors((0, 1))
Q -= set(G)

while Q:
    for p in list(Q):
        qs = {G[q] for q in neighbors(p) if q in G}
        candidates = set(manual) - set(G.values())
        for q in qs:
            candidates &= manual[q]
        if len(candidates) == 1:
            G[p] = list(candidates)[0]
            Q |= neighbors(p)
            Q -= set(G)
            break

i = S // 2
print(G[(i, i)])

# The light with ID 1 goes at coordinates 47,30.
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.
R = {v: (S - x + 19, y + 26) for (x, y), v in G.items()}
print(R[1])
print(R[2])
print(R[3])
print(R[2026])
