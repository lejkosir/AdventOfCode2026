with open("input") as file:
    summed = 0
    allone = ""
    for line in file:
        l = line[:-1]
        allone += l
    l = allone
    for i in range(1, len(l)+1):
        buckets = [l[0+j::i] for j in range(i)]
        s = []
        for b in buckets:
            unique = set(b)
            if "?" in unique:
                unique.remove("?")
            s.append(unique)
        if all([True if len(b) == 1 or b == set() else False for b in s]):
            summed += len(s)
            break
    print(summed)