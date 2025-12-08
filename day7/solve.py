import sys
import time
import os
from pprint import pprint

filename = sys.argv[1]


def process_file(filename):
    with open(filename) as file:
        content = [i.strip() for i in file.readlines()]
        return content


# print(len(data))
# print(len(data[0]))


def printlist(array):
    for i in array:
        print("".join(i))


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def p1():
    data = process_file(filename)
    # This is a simple bfs
    data = [list(i) for i in data]
    start_point = None
    start_point = (1, data[0].index("S"))
    # print(start_point)
    queue = [start_point]
    visited = []
    ans = 0

    while len(queue) != 0:
        x, y = queue.pop(0)

        # If we already visited the node dont do again
        if (x, y) in visited:
            continue

        if data[x][y] == "^":
            ans += 1
            if (x, y + 1) not in visited:
                queue.append((x, y + 1))
            if (x, y - 1) not in visited:
                queue.append((x, y - 1))
        else:
            data[x][y] = "|"
            if x + 1 in range(len(data)):
                queue.append((x + 1, y))

        visited.append((x, y))

        clear()
        # printlist(data)
        print(len(queue))

    printlist(data)
    print(ans)


# s = time.perf_counter()
# p1()
# e = time.perf_counter()


def p2():
    data = process_file(filename)
    data = [list(i) for i in data]
    visited = set()
    stack = [((1, data[0].index("S")), [(1, data[0].index("S"))])]
    paths = []

    while len(stack) != 0:
        coords, curr_path = stack.pop()
        # print(stack)
        x, y = coords

        if (x, y) in curr_path[:-1]:
            continue

        if data[x][y] == "^":
            if (x, y - 1) not in visited:
                stack.append(((x, y - 1), curr_path + [(x, y - 1)]))
            if (x, y + 1) not in visited:
                stack.append(((x, y + 1), curr_path + [(x, y + 1)]))
        else:
            data[x][y] = "|"
            if x + 1 in range(len(data)):
                stack.append(((x + 1, y), curr_path + [(x + 1, y)]))
            else:
                paths.append(curr_path)

        clear()
        printlist(data)
    pprint(len(paths))


p2()
