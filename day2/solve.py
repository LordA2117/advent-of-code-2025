import sys
from itertools import batched

filename = sys.argv[1]


def process_input(filename):
    with open(filename, mode="r") as file:
        contents = [_.strip() for _ in file.readlines()][0].split(",")
        contents = [(int(i.split("-")[0]), int(i.split("-")[1])) for i in contents]
        return contents


def partition(string, chunk_size):
    chunks = ["".join(i) for i in list(batched(string, chunk_size))]
    return chunks


# print(partition("2121212118", 1))


def p1():
    contents = process_input(filename)
    # print(contents)
    ans = 0
    for start, end in contents:
        for i in range(start, end + 1):
            s = str(i)
            if s[: len(s) // 2] == s[len(s) // 2 :]:
                # print(i)
                ans += i

    print(ans)


def p2():
    contents = process_input(filename)
    ans = 0
    for start, end in contents:
        for i in range(start, end + 1):
            s = str(i)
            for j in range(1, len(s) // 2 + 1):
                chunks = partition(s, j)
                # print(chunks)
                if len(set(chunks)) == 1:
                    # print(i)
                    ans += i
                    break
    print(ans)


p1()
p2()
