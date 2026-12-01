import math
from collections import defaultdict

with open("input") as file:
    d = defaultdict()

    for a in [a[:-1] for a in file]:
        d[a] = d.get(a, 0) + 1

    sort = [int(a[0]) for a in (sorted(d.items(), key=lambda x: x[1], reverse=True))]

    print("Part 1: " + str(math.prod(sort[:3])) + " Part 2: " + str(math.prod(sort[-3:])))