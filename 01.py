from collections import Counter
from functools import reduce
from operator import mul
import fileinput

c = [x[0] for x in Counter(map(int, fileinput.input())).most_common()]

print(reduce(mul, c[:3]))
print(reduce(mul, c[-3:]))
