from collections import defaultdict

def instruction_sorter(instructions):
    d = defaultdict(int)
    roygb = "roygbv"
    for instruction in instructions:
        d[instruction] += 1
    sorted_instructions = ""
    for i in range(0, -len(roygb), -1):
        sorted_instructions += roygb[i] * d[roygb[i]]
    return sorted_instructions


with open("test") as file:
    roygb = "roygbv"
    instructions = instruction_sorter(file.readline()[:-1])
    position, counter = 0, 0
    for instruction in instructions:
        counter += 1
        if position == (len(roygb) - 1):
            position = 0
        else:
            position += 1
        while roygb[position] != instruction:
            if position == (len(roygb) - 1):
                position = 0
            else:
                position += 1
            counter += 1
    print(counter)
