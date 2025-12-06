import sys

filename = sys.argv[1]


def process_file(filename):
    with open(filename, mode="r") as file:
        content = [list(_.strip()) for _ in file.readlines()]
        return content


data = process_file(filename)


def get_neighbours(grid: list[str], coordinates: tuple[int, int]):
    R = len(grid)
    C = len(grid[0])
    r, c = coordinates
    neighbours = []

    if (r + 1) in range(R):
        neighbours.append((r + 1, c))
    if (r - 1) in range(R):
        neighbours.append((r - 1, c))
    if (c - 1) in range(C):
        neighbours.append((r, c - 1))
    if (c + 1) in range(C):
        neighbours.append((r, c + 1))
    # Diagonal elements
    if (r + 1) in range(R) and (c + 1) in range(C):
        neighbours.append((r + 1, c + 1))
    if (r - 1) in range(R) and (c + 1) in range(C):
        neighbours.append((r - 1, c + 1))
    if (r + 1) in range(R) and (c - 1) in range(C):
        neighbours.append((r + 1, c - 1))
    if (r - 1) in range(R) and (c - 1) in range(C):
        neighbours.append((r - 1, c - 1))

    return neighbours


# print(get_neighbours(data, (3, 4)))


def p1():
    ans = 0
    for i in range(len(data)):
        for j in range(len(data[i])):
            if data[i][j] == "@":
                neighbours = get_neighbours(data, (i, j))
                roll_count = 0
                for r, c in neighbours:
                    if data[r][c] == "@":
                        roll_count += 1
                if roll_count < 4:
                    ans += 1
    print(ans)


def p2():
    ans = 0
    global_rolls = []  # All the accessible rolls
    for i in range(len(data)):
        for j in range(len(data[i])):
            if data[i][j] == "@":
                neighbours = get_neighbours(data, (i, j))
                roll_count = 0
                for r, c in neighbours:
                    if data[r][c] == "@":
                        roll_count += 1
                if roll_count < 4:
                    ans += 1
                    global_rolls.append((i, j))

    for r, c in global_rolls:
        data[r][c] = "x"

    while len(global_rolls) > 0:
        for i in range(len(data)):
            for j in range(len(data[i])):
                if data[i][j] == "@":
                    neighbours = get_neighbours(data, (i, j))
                    roll_count = 0
                    for r, c in neighbours:
                        if data[r][c] == "@":
                            roll_count += 1
                    if roll_count < 4:
                        ans += 1
                        global_rolls.append((i, j))

        for r, c in global_rolls:
            data[r][c] = "x"
        print(ans)


p1()
print("_" * 100)
p2()
