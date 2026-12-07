with open("input") as file:
    queue = []
    for line in file:
        l = line[:-1]
        if "is at" in l:
            s = l.split(" is at ")
            intcoords = (int(s[1].split(",")[0]), int(s[1].split(",")[1]))
            queue.append(("isat", s[0], intcoords))
        if " is between " in l:
            s = l.split(" is between ")
            who = s[0]
            s1, s2 = s[1].split(" and ")
            queue.append(("between", who, s1, s2))
        if " from " in l:
            s = l.split(" from ")
            who, where = s[0].split(" is ")
            coords = where.split(",")
            intcoords = (int(coords[0]), int(coords[1]))
            fromwho = s[1]
            queue.append(("moved", who, intcoords, fromwho))

    locations = {}
    c = 0
    prev = 999999999999
    while queue:
        if len(queue) == prev:
            c += 1
        else:
            prev = len(queue)
        if c >= 100:
            print(queue)
            break
        for x in queue:
            if x[0] == "isat":
                locations[x[1]] = x[2]
                queue.remove(x)
            if x[0] == "moved":
                if x[3] in locations:
                    locations[x[1]] = (locations[x[3]][0] + x[2][0], locations[x[3]][1] + x[2][1])
                    queue.remove(x)
            else:
                if x[2] in locations and x[3] in locations:
                    locations[x[1]] = ((locations[x[2]][0] + locations[x[3]][0]) // 2, (locations[x[2]][1] + locations[x[3]][1]) // 2)
                    queue.remove(x)
    print(locations["SHOVEL"])
    # jebes z3
    print(locations["X"])
