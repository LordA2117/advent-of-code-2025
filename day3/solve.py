import sys

filename = "sample.txt"
if len(sys.argv) == 2:
    filename = sys.argv[1]


with open(filename, mode='r') as file:
    contents = [_.strip() for _ in file.readlines()]

print(contents)


def get_biggest_num(string: str, length: int):
    if length == 1:
        return max(string)

    first_dig = max(string[:-(length -1)])
    i = string.index(first_dig)
    return first_dig + get_biggest_num(string[(i+1):], length -1)

def p1():
    res = 0
    for i in contents:
        res += int(get_biggest_num(i, 2))
    return res

def p2():
    res = 0
    for i in contents:
        res += int(get_biggest_num(i, 12))
    return res

print(f"Part 1: {p1()}")
print(f"Part 2: {p2()}")
