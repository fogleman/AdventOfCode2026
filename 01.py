import collections
import fileinput

values = list(map(int, fileinput.input()))
counter = collections.Counter(values)

top = [x[0] for x in counter.most_common(3)]
print(top[0] * top[1] * top[2])

bottom = [x[0] for x in counter.most_common()[-3:]]
print(bottom[0] * bottom[1] * bottom[2])
