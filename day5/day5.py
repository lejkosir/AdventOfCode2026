from itertools import permutations, combinations, combinations_with_replacement


def matcher(p, disp):
    p = p[1:-1]
    if "->" in p:
        a, b = p.split("->")
        return disp.replace(str(a), str(b))
    elif "/" in p:
        return str(int(disp) // int(p[1:]))
    elif "*" in p:
        return str(int(disp) * int(p[1:]))
    elif p == "oct":
        return str(oct(int(disp))[2:])
    elif p == "bksp":
        disp = disp[:-1]
        return "0" if disp == "" else disp
    else:
        return disp + p if disp != "0" else p


# part 1 :(
with open("input") as file:
    for line in file:
        l = line[:-1]
        instructions = l.split(" ")
        combs = list(combinations_with_replacement(instructions, 3)) + list(combinations_with_replacement(instructions, 2)) + list(combinations_with_replacement(instructions, 1))
        summed = 0
        all_nums = set()
        for comb in combs:
            perms = permutations(comb)
            for perm in perms:
                disp = "0"
                for p in perm:
                    disp = matcher(p, disp)
                if disp not in all_nums:
                    all_nums.add(disp)
                    summed += 1
        print(sum([int(a) for a in all_nums]))

import sys
sys.setrecursionlimit(100000)

# part 2 :)
def recur(disp, p):
    disp = matcher(p, disp)
    if disp not in all_nums and len(disp) <= 4:
        all_nums.add(disp)
        for ins in instructions:
            recur(disp, ins)
    else:
        return


with open("input") as file:
    for line in file:
        l = line[:-1]
        instructions = l.split(" ")
        summed = 0
        all_nums = set()
        disp = "0"
        for ins in instructions:
            recur(disp, ins)
        print(sum([int(a) for a in all_nums]))











