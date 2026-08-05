import sys
import math
import time
import numpy as np
import shapely
from itertools import combinations

filename = "sample.txt"
if len(sys.argv) == 2:
    filename = sys.argv[1]

with open(filename, mode='r') as file:
    contents = [_.strip() for _ in file.readlines()]

coords = [(int(_.split(',')[0]), int(_.split(',')[1])) for _ in contents]

def find_area(c1: tuple[int, int], c2: tuple[int, int]):
    a,b = c1
    c,d = c2
    if a == c or b == d:
        return int(math.dist(c1, c2)) + 1

    s1 = int(math.dist((a,d), (c,d))) + 1
    s2 = int(math.dist((a,b), (a,d))) + 1
    return s1*s2


def p1():
    """
    1. If 2 points are in a straight line, the area is simply the length of the line
    2. If 2 points are diagonal with coords (a,b) and (c,d), the other 2 points of the rectangle are just (a,d) and (c,b)
    """
    area = 0
    for i in range(len(coords)):
        c1 = coords[i]
        for j in range(i+1, len(coords)):
            c2 = coords[j]
            ar = find_area(c1, c2)
            if ar > area:
                area = ar
    return area

s = time.time()
print(f"Part 1: {p1()}")
e = time.time()
print(f"Executed in {e-s}s")

def on_segment(x1, y1, x2, y2, x, y):
    c = (x - x1) * (y2 - y1) - (y - y1) * (x2 - x1)

    if c != 0:
        return False

    return (min(x1, x2) <= x <= max(x1, x2) and
            min(y1, y2) <= y <= max(y1, y2))

def isInside(arr, x, y):
    n = len(arr)
    inside = False

    j = n - 1

    for i in range(n):
        x1, y1 = arr[i]
        x2, y2 = arr[j]

        # Point lies on the current edge
        if on_segment(x1, y1, x2, y2, x, y):
            return True

        # Check whether the horizontal ray from (x, y)
        # intersects the current edge
        intersect = ((y1 > y) != (y2 > y) and
                     x < (x2 - x1) * (y - y1) / (y2 - y1) + x1)

        if intersect:
            inside = not inside

        j = i

    return inside


def p2():
    """
    This has to satisfy 2 conditions,
    1. All 4 points are inside the polygon
    2. In case of a concave polygon, we have to invalidate the points that it finds outside the green tile area
    """
    pgn = shapely.Polygon(coords)
    # print(pgn)

    largest_area_p2 = 0

    for p1, p2 in combinations(coords, 2):
        x_min, x_max = min(p1[0], p2[0]), max(p1[0], p2[0])
        y_min, y_max = min(p1[1], p2[1]), max(p1[1], p2[1])
        area = (x_max - x_min + 1) * (y_max - y_min + 1)

        if pgn.contains(shapely.box(x_min, y_min, x_max, y_max)):
            largest_area_p2 = max(largest_area_p2, area)

    return largest_area_p2

s = time.time()
print(f"Part 2: {p2()}")
e = time.time()
print(f"Executed in {e-s}s")
