import fileinput

def fs(x):
    return frozenset(x)

TILES = fs('|-F7LJ')
TIMES = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
DIRS = [
    ( 0, -1, fs('|F7'), fs('|LJ'), fs('-F7')),
    ( 0,  1, fs('|LJ'), fs('|F7'), fs('-LJ')),
    (-1,  0, fs('-FL'), fs('-7J'), fs('|FL')),
    ( 1,  0, fs('-7J'), fs('-FL'), fs('|7J')),
]

grid = list(map(list, ''.join(fileinput.input()).split()))
w, h = len(grid[0]), len(grid)

def get(x, y):
    return '#' if x < 0 or y < 0 or x >= w or y >= h else grid[y][x]

def update():
    changed = False
    for y in range(h):
        for x in range(w):
            c = get(x, y)
            if c != '.':
                continue
            valid = set(TILES)
            for dx, dy, a, b, c in DIRS:
                n = get(x + dx, y + dy)
                if n in a:
                    valid -= c
                elif n != '.':
                    valid -= b
            if len(valid) == 1:
                grid[y][x] = list(valid)[0]
                changed = True
    return changed

def score():
    total = 0
    for y in range(h):
        for x in range(w):
            t = TIMES.get(get(x, y), 0)
            f = 1 + y + 1000 * x
            total += t * f
    return total

while update():
    pass

print(score())
