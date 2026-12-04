# part1
with open("input") as file:
    trees = []
    field = []
    for y, line in enumerate(file):
        field.append(line[:-1])
        for x, char in enumerate(line[:-1]):
            if char == "#":
                trees.append((y,x))
    counter = 0
    for tree in trees:
        horizontal = []
        vertical = []
        for y in range(tree[0] + 1, len(field)):
            if field[y][tree[1]] == "#":
                vertical.append((y,tree[1]))
        for x in range(tree[1] + 1, len(field[0])):
            if field[tree[0]][x] == "#":
                horizontal.append((tree[0],x))

        for tree2 in horizontal:
            if (tree[0] + tree2[1]-tree[1],tree[1]) in vertical and (tree[0] + tree2[1]-tree[1], tree2[1]) in trees:
                counter += 1
    print(counter)

#part2
with open("input") as file:
    trees = []
    field = []
    for y, line in enumerate(file):
        field.append(line[:-1])
        for x, char in enumerate(line[:-1]):
            if char == "#":
                trees.append((y,x))
    counter = 0
    for tree in trees:
        candidates = []
        for y in range(tree[0], len(field)):
            for x in range(tree[1] + 1, len(field)):
                try:
                    if field[y][x] == "#":
                        candidates.append((y,x))
                except IndexError:
                    pass
        for candidate in candidates:
            y_dist = candidate[0] - tree[0]
            x_dist = candidate[1] - tree[1]
            if (candidate[0] + x_dist, candidate[1] - y_dist) in trees and ((candidate[0] + x_dist) - y_dist, (candidate[1] - y_dist) -x_dist) in trees:
                counter += 1
    print(counter)