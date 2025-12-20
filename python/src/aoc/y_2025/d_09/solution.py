import functools
import itertools
from pprint import pprint

import peek

from aoc.tools.grid import create_grid_dict_from_string


def parse(puzzle_input):
    return [
        tuple(int(char) for char in line.split(","))
        for line in puzzle_input.splitlines()
    ]


def part_1(parsed_input):
    sorted_rectangles = get_rectangles(parsed_input)
    return sorted_rectangles[0][2]


def part_2(parsed_input):
    # peek(parsed_input)

    green_tiles = []

    for a, b in zip(parsed_input[:-1], parsed_input[1:]):
        green_tiles.append(get_segment(a, b))

    sorted_rectangles = get_rectangles(parsed_input)

    def is_rectangle_tiled(a, b):

        if any(
            is_segment_overlap(green_tile_segment, rect_segment)
            for green_tile_segment in green_tiles
            for rect_segment in get_perimeter(a, b)
        ):
            return False

        return True

    peek(len(sorted_rectangles))
    counter = 0
    for rect in sorted_rectangles:
        if counter % 50 == 0:
            print(counter)
        counter += 1
        if is_rectangle_tiled(rect[0], rect[1]):
            print(counter)
            return rect


def is_segment_overlap(segment_a, segment_b):
    """
    >>> is_segment_overlap(((0, 1), 0, (0, 100)), ((1, 0), 50, (-25, 25)))
    True
    >>> is_segment_overlap(((0, 1), 0, (0, 100)), ((1, 0), 50, (10, 25)))
    False
    >>> is_segment_overlap(((0, 1), 0, (-10, 10)), ((1, 0), 0, (-5, 5)))
    True
    >>> is_segment_overlap(((0, 1), 0, (-10, 10)), ((1, 0), 0, (5, 10)))
    False
    >>> is_segment_overlap(((0, 1), 0, (0, 10)), ((1, 0), 5, (-5, 0)))
    False
    >>> is_segment_overlap(((0, 1), 0, (0, 10)), ((1, 0), 5, (0, 5)))
    False
    >>> is_segment_overlap(((0, 1), 0, (0, 5)), ((1, 0), 5, (-5, 5)))
    False
    >>> is_segment_overlap(((0, 1), 0, (0, 5)), ((1, 0), 5, (0, 5)))
    False
    >>> is_segment_overlap(((0, 1), 0, (0, 10)), ((0, 1), 0, (2, 8)))
    False
    """
    a_dir, a_const, a_range = segment_a
    b_dir, b_const, b_range = segment_b

    if a_dir[0] == 0 and b_dir[0] == 0:
        return False

    if a_dir[1] == 0 and b_dir[1] == 0:
        return False

    a_min, a_max = a_range
    b_min, b_max = b_range

    if not (b_min < a_const < b_max):
        return False

    if not (a_min < b_const < a_max):
        return False

    return True


def get_segment(point_a, point_b):
    direction = get_direction(point_a, point_b)

    d_x, d_y = direction

    if d_x == 0:
        return direction, point_a[0], sorted([point_a[1], point_b[1]])
    return direction, point_a[1], sorted([point_a[0], point_b[0]])


def get_perimeter(point_a, point_b):
    ax, ay = point_a
    bx, by = point_b

    return [
        get_segment((ax, ay), (ax, by)),
        get_segment((ax, by), (bx, by)),
        get_segment((bx, by), (bx, ay)),
        get_segment((bx, ay), (ax, ay)),
    ]


def get_rectangles(points):
    rectangles = set()
    for a, b in itertools.combinations(points, 2):
        rectangles.add((a, b, area(a, b)))

    return list(reversed(sorted(rectangles, key=lambda r: r[2])))


def add_tuple(a, b):
    return a[0] + b[0], a[1] + b[1]


def get_direction(a, b):
    if a[0] == b[0]:
        if a[1] > b[1]:
            return (0, -1)
        return (0, 1)

    if a[0] > b[0]:
        return (-1, 0)
    return (1, 0)


def is_inside(point, walls, max=100_000, min=0):
    direction = 0
    if point[0] - max < point[0] - min:
        direction = 1
    else:
        direction = -1

    count = 0
    for x in range(point[0], max if direction == 1 else min, direction):
        if (point[0] + x, point[1]) in walls:
            count += 1

    if count % 2 == 0:
        return False
    return True


def shoelace(points):
    """
    >>> shoelace([(2, 7), (10, 1), (8, 6), (11, 7), (7, 10)])
    32
    """

    sum_a = 0
    sum_b = 0
    for a, b in zip(points, points[1:] + points[0:1]):
        sum_a += a[0] * b[1]
        sum_b += a[1] * b[0]

    return (sum_a - sum_b) / 2


def area(a, b):
    height = abs(a[0] - b[0]) + 1
    width = abs(a[1] - b[1]) + 1
    return height * width


if __name__ == "__main__":
    import doctest

    doctest.run_docstring_examples(is_segment_overlap, globals())

    # part_2([(7, 1), (11, 1), (11, 7), (9, 7), (9, 5), (2, 5), (2, 3), (7, 3)])
