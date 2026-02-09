import sys
from math import sqrt
from scipy.spatial import ConvexHull
from pprint import pprint
import matplotlib.pyplot as plt
import numpy as np
from shapely.geometry import MultiPoint
from shapely.ops import unary_union
from shapely import concave_hull
from shapely.geometry import Point

filename = sys.argv[1]


def process_file(filename):
    with open(filename) as file:
        contents = [i.strip() for i in file.readlines()]
        return [tuple(map(int, i.split(","))) for i in contents]


def find_area(r1, c1, r2, c2):
    return (abs(r2 - r1) + 1) * (abs(c2 - c1) + 1)


def find_dist(r1, c1, r2, c2):
    return sqrt((r2 - r1) ** 2 + (c2 - c1) ** 2)


def p1():
    data = process_file(filename)
    area = 0
    dist = 0
    pts = []
    for i in data:
        c1, r1 = i
        for j in data:
            c2, r2 = j
            if c1 == c2 and r1 == r2:
                continue
            else:
                curr_area = find_area(r1, c1, r2, c2)
                curr_dist = find_dist(r1, c1, r2, c2)
                # if dist < curr_dist:
                #     dist = curr_dist
                #     area = find_area(r1, c1, r2, c2)
                #     pts = [(r1, c1), (r2, c2)]
                if curr_area > area:
                    area = curr_area
                    pts = [(r1, c1), (r2, c2)]

                    # print(abs(r2 - r1 + 1), abs(c2 - c1 + 1))

    print(area)
    # print(dist)
    print(pts)


def render_grid(grid):
    for i in grid:
        print("".join(i))


def is_adjacent(c1, r1, c2, r2):
    return (c1 == c2) ^ (r1 == r2)  # This will return 0 if the data r the same


print(is_adjacent(7, 1, 7, 3))


def point_in_hull(c, r, hull):
    point = Point(c, r)
    return hull.contains(point) or hull.touches(point)


def p2():
    data = process_file(filename)

    points = np.array(data)
    mp = MultiPoint(data)

    alpha = 1.5
    hull = concave_hull(mp)
    # print(hull)

    # print(hull.contains(Point(19, 2)))
    area = 0
    pts = []
    for i in data:
        c1, r1 = i
        # print(i)
        for j in data:
            # print(j)
            c2, r2 = j
            if (c1 == c2) and (r1 == r2):
                continue
            else:
                # print([(c1, r1), (c2, r2), (c1, r2), (c2, r1)])
                in_hull = all(
                    point_in_hull(x, y, hull)
                    for x, y in [(c1, r1), (c2, r2), (c1, r2), (c2, r1)]
                )
                if in_hull:
                    curr_area = find_area(r1, c1, r2, c2)
                    if curr_area > area:
                        area = curr_area
                        pts = [(c1, r1), (c2, r2)]
    print(area)
    print(pts)


p2()
