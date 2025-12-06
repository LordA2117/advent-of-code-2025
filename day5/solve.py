import sys
from itertools import chain
from copy import deepcopy

filename = sys.argv[1]


def process_file(filename):
    with open(filename, mode="r") as file:
        contents = [_.strip() for _ in file.readlines()]
        ranges = []
        i = 0
        while contents[i]:
            ranges.append(contents.pop(0))
        return ranges, [_ for _ in contents if _]


def p1():
    ans = 0
    ranges, ids = process_file(filename)

    for i in ids:
        for r in ranges:
            s, l = r.split("-")
            s = int(s)
            l = int(l)
            if int(i) in range(s, l + 1):
                ans += 1
                break
    print(ans)


# Fully overlapping ranges yields lesser than normal see random.txt
def p2():
    ranges, ids = process_file(filename)
    ranges = [tuple(map(int, r.split("-"))) for r in ranges]
    ranges.sort(key=lambda x: x[0])

    merged = []
    for start, end in ranges:
        if not merged:
            merged.append((start, end))
            continue

        last_start, last_end = merged[-1]

        if start <= last_end + 1:
            merged[-1] = (last_start, max(last_end, end))
        else:
            merged.append((start, end))

    ans = sum(end - start + 1 for start, end in merged)

    print(ans)


p1()
p2()
