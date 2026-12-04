import fileinput

grid = ''.join(fileinput.input()).strip().split('\n')
w, h = len(grid[0]), len(grid)

def empty(x, y):
    if x < 0 or y < 0 or x >= w or y >= h:
        return True
    return grid[y][x] != '#'

count = 0
seen = set()
for x0 in range(w):
    for y0 in range(h):
        if empty(x0, y0):
            continue
        for x1 in range(x0 + 1, w):
            y1 = y0 + (x1 - x0)
            if empty(x1, y0) or empty(x0, y1) or empty(x1, y1):
                continue
            count += 1
        for dx in range(w - x0):
            for dy in range(h - y0):
                if dx == 0 and dy == 0:
                    continue
                coords = [
                    (x0, y0), (x0 + dx, y0 + dy),
                    (x0 + dx - dy, y0 + dy + dx), (x0 - dy, y0 + dx)]
                if any(empty(*c) for c in coords):
                    continue
                seen.add(tuple(sorted(coords)))
print(count)
print(len(seen))
