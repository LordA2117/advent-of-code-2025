import sys
import numpy as np
from pprint import pprint

filename = sys.argv[1]


def process_file(filename):
    with open(filename) as file:
        contents = [_.strip().split(" ") for _ in file.readlines()]
        for i in range(len(contents)):
            row = contents[i]
            row = [j for j in row if j]
            contents[i] = row
    return np.transpose(contents).tolist()


def process_file_p2(filename):
    with open(filename) as file:
        contents = [_.replace("\n", "") for _ in file.readlines()]
    return contents


data = process_file(filename)


def p1():
    ans = 0
    for row in data:
        # print(row)
        operator = row[-1]
        if operator == "*":
            row[-1] = "1"
            res = 1
            for j in row:
                res = res * int(j)
            ans += res
            # print(res)
        else:
            res = 0
            row[-1] = "0"
            for j in row:
                res += int(j)
            ans += res
            # print(res)
    print(ans)


# p1()


def p2():
    data = process_file(filename)
    # print(data)
    col_max_lengths = {}  # Maximum length of digit in each column
    for i in range(len(data)):
        col = data[i]
        max_length = 0
        for r in col:
            if len(r) > max_length:
                max_length = len(r)
        col_max_lengths[i] = max_length

    col_operators = {}
    for i in range(len(data)):
        col_operators[i] = data[i][-1]

    data = process_file_p2(filename)
    data.pop(len(data) - 1)

    ans = 0
    j = 0
    for col_no in col_max_lengths:
        i = 0
        counter = 0
        operator = col_operators[col_no]
        if operator == "+":
            res = 0
        else:
            res = 1
        while counter < col_max_lengths[col_no]:
            num = ""
            for row in data:
                num += row[j]
            # num += "|"
            j += 1
            counter += 1
            # print(num)
            if operator == "*":
                res *= int(num)
            else:
                res += int(num)
        ans += res
        j += 1
    print(ans)


p1()
p2()
