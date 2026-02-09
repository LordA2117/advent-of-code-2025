import sys

filename = sys.argv[1]


def process_file(filename):
    with open(filename) as file:
        contents = [i.strip() for i in file.readlines()]
        return [tuple(map(int, i.split(","))) for i in contents]
