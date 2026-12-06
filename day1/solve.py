from collections import Counter
from math import prod

with open("input.txt") as f:
    ids = [int(line) for line in f.read().split()]

ordered = [id_ for id_, _ in Counter(ids).most_common()]

print("Part 1:", prod(ordered[:3]))
print("Part 2:", prod(ordered[-3:]))