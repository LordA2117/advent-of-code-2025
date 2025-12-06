import sys
from pprint import pprint

filename = sys.argv[1]


def process_input(filename):
    with open(filename) as file:
        content = [_.strip() for _ in file.readlines()]
        return content


data = process_input(filename)
# print(data)


def p1():
    ans = 0
    for string in data:
        largest = 0
        for i in range(len(string)):
            for j in range(i + 1, len(string)):
                num = (10 * int(string[i])) + int(string[j])
                if num > largest:
                    largest = num
        ans += largest
    print(ans)


def p2():
    ans = 0
    pass


p2()
