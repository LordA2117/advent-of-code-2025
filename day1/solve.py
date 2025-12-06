import sys
from termcolor import colored

filename = sys.argv[1]


def process_file(filename):
    with open(filename, mode="r") as file:
        content = [_.strip() for _ in file.readlines()]
        rotations = [(i[0].lower(), int(i[1:])) for i in content]
        return rotations


def p1():
    rotations = process_file(filename)
    num_zeroes = 0
    start_index = 50

    print(f"The dial starts by pointing at {start_index}")

    for d, r in rotations:
        if d.lower() == "l":
            for _ in range(r):
                if start_index == 0:
                    # num_zeroes += 1
                    start_index = 100

                start_index -= 1

        if d.lower() == "r":
            for _ in range(r):
                if start_index == 100:
                    # num_zeroes += 1
                    start_index = 0

                start_index += 1

        if start_index == 0 or start_index == 100:
            num_zeroes += 1
        # print(
        #     f"The dial is rotated by {d}{r} to point at {colored(start_index, 'red') if start_index == 0 or start_index == 100 else start_index}"
        # )

    print(num_zeroes)


p1()


def p2():
    rotations = process_file(filename)
    num_zeroes = 0
    start_index = 50
    arr = [_ for _ in range(100)]

    print(f"The dial starts by pointing at {start_index}")

    for d, r in rotations:

        if d == "l":
            for _ in range(r):
                start_index -= 1
                start_index = start_index % 100
                if arr[start_index] == 0:
                    num_zeroes += 1

        if d == "r":
            for _ in range(r):
                start_index += 1
                start_index = start_index % 100
                if arr[start_index] == 0:
                    num_zeroes += 1

    print(num_zeroes)


p2()
