with open("input") as file:
    cons = {}
    for line in file:
        l = line[:-1]
        s = l.split("-")
        left = s[0]
        right = s[1].split(",")
        if left in cons:
            for x in right:
                cons[left].append(x)
        else:
            cons[left] = right
        for x in right:
            if x in cons:
                cons[x].append(left)
            else:
                cons[x] = [left]
    print(cons)
    depths = {}
    #bfs
    for ccc in cons:
        queue = [ccc]
        explored = []
        c = 0
        while queue:
            # print(queue)
            cur = queue.pop(0)
            if cur in explored:
                continue
            else:
                explored.append(cur)
                for x in cons[cur]:
                    queue.append(x)
                if len(cons[cur]) <= 3:
                    depths[cur] = c
                    break
                else:
                    c += 1
        depths[ccc] = c
    print(sorted(depths.items(), key=lambda kv: kv[1]))




