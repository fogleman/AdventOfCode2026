import fileinput

tokens = ''.join(fileinput.input()).split()
seed = tokens[1]
start = int(tokens[4]) - 1
length = int(tokens[7])

s = seed
i = 0
while True:
    if start + length <= len(s):
        break
    s += ''.join(reversed(s[i:i+i+1]))
    i += 1

print(s[start:start+length])

from math import isqrt

def f(i):
    x = i - len(seed)
    k = (isqrt(8 * x + 1) - 1) // 2
    return k * (k + 5) // 2 - x

def g(i):
    return i if i < len(seed) else g(f(i))

N = start + 100000000000000
print(''.join(seed[g(i)] for i in range(N, N + length)))
