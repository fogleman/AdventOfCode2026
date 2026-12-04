import fileinput

grid = ''.join(fileinput.input()).strip().split('\n')
w = len(grid[0])
h = len(grid)

def empty(y, x):
    if x < 0 or y < 0 or x >= w or y >= h:
        return True
    return grid[y][x] != '#'

count = 0
for x0 in range(w):
    for y0 in range(h):
        if grid[y0][x0] != '#':
            continue
        for x1 in range(x0 + 1, w):
            if grid[y0][x1] != '#':
                continue
            y1 = y0 + (x1 - x0)
            if y1 >= h:
                continue
            if grid[y1][x0] != '#':
                continue
            if grid[y1][x1] != '#':
                continue
            count += 1
print(count)

def show(points):
    points = set(points)
    for y in range(h):
        for x in range(w):
            if (x, y) in points:
                print('#', end='')
            else:
                print('.', end='')
        print()

# count = 0
seen = set()
for x0 in range(w):
    for y0 in range(h):
        if empty(y0, x0):
            continue
        for dx in range(-w, w):
            for dy in range(-w, w):
                if dx == 0 and dy == 0:
                    continue
                if empty(y0+dy, x0+dx):
                    continue
                if empty(y0+dy+dx, x0+dx-dy):
                    continue
                if empty(y0+dy+dx-dy, x0+dx-dy-dx):
                    continue
                coords = [(x0, y0), (x0+dx, y0+dy), (x0+dx-dy, y0+dy+dx), (x0+dx-dy-dx, y0+dy+dx-dy)]
                if len(set(coords)) != 4:
                    continue
                seen.add(tuple(sorted(coords)))
# print(seen)
# for x in sorted(seen):
#     show(x)
#     print()
print(len(seen))
