import fileinput

lines = [line.rstrip() for line in fileinput.input()]

for part in range(2):
    total = 0
    for line in lines:
        for n in range(1, len(line) + 1):
            tokens = [line[i:i+n] for i in range(0, len(line), n)]
            if all(len(set(t[i] for t in tokens if len(t) > i) - {'?'}) <= 1 for i in range(n)):
                total += n
                break
    print(total)
    lines = [''.join(lines)]
