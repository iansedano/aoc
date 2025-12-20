import re
from pprint import pprint
from typing import Iterable

import peek

from aoc.tools.grid import create_grid_dict_from_string


def parse(puzzle_input):
    segments = puzzle_input.split("\n\n")
    shapes = segments[:6]
    regions = segments[6]

    shapes = [re.sub(r"^\d:\n", "", shape).splitlines() for shape in shapes]

    shape_points = []
    for shape in shapes:
        points = set()
        for y, line in enumerate(shape):
            for x, char in enumerate(line):
                if char == "#":
                    points.add((x, y))
        shape_points.append(points)

    regions = [
        tuple(part for part in region.split(":"))
        for region in regions.splitlines()
    ]

    regions = [
        (
            tuple(int(d) for d in dims.split("x")),
            tuple(int(r) for r in requirements.strip().split(" ")),
        )
        for dims, requirements in regions
    ]
    return shape_points, regions


def part_1(parsed_input):
    shapes: list[set[tuple[int, int]]]
    regions: list[tuple[int]]
    shapes, regions = parsed_input

    shape_variations = [get_variations(shape) for shape in shapes]

    sum = 0
    for space, counts in regions:
        shape_variations_to_fit = []
        for i, count in enumerate(counts):
            for _ in range(count):
                shape_variations_to_fit.append(shape_variations[i])
        print(space)
        sum += do_shapes_fit(shape_variations_to_fit, space)

    return sum


def part_2(parsed_input):
    return


def do_shapes_fit(shape_variations_to_fit, space, occupied=None):
    occupied = set() if occupied is None else occupied

    if not shape_variations_to_fit:
        return True

    min_required_space = sum(
        len(next(iter(shape_variations)))
        for shape_variations in shape_variations_to_fit
    )

    if min_required_space > space[0] * space[1] - len(occupied):
        return False

    positions_left = (
        (x, y)
        for y in range(space[1])
        for x in range(space[0])
        if (x, y) not in occupied
    )

    for next_cell in positions_left:
        for shape_var_idx, shape_variations in enumerate(
            shape_variations_to_fit
        ):
            for shape in shape_variations:

                would_cover = {
                    (point[0] + next_cell[0], point[1] + next_cell[1])
                    for point in shape
                }

                if not any(
                    point in occupied for point in would_cover
                ) and not any(
                    x > space[0] or y > space[1] for x, y in would_cover
                ):

                    return do_shapes_fit(
                        shape_variations_to_fit[:shape_var_idx]
                        + shape_variations_to_fit[shape_var_idx + 1 :],
                        space,
                        occupied | would_cover,
                    )

    return False


def get_variations(shape: list[tuple[int, int]]):
    """
    >>> sorted(get_variations([(1, 1), (0, 1), (1, 0)]))
    ... # doctest: +NORMALIZE_WHITESPACE
    [((0, 0), (0, 1), (1, 0)),
     ((0, 0), (0, 1), (1, 1)),
     ((0, 0), (1, 0), (1, 1)),
     ((0, 1), (1, 0), (1, 1))]
    """

    variations = set()

    shape = normalize(shape)

    for _ in range(4):
        variations.add(reflect_shape(shape))
        variations.add(shape)
        shape = rotate_shape(shape)

    return variations


def rotate_shape(shape):
    return normalize([rotate(point) for point in shape])


def reflect_shape(shape):
    return normalize([reflect(point) for point in shape])


def rotate(point):
    return (point[1], -point[0])


def reflect(point):
    return (-point[0], point[1])


def normalize(shape: list):
    min_x = min_y = float("inf")

    for x, y in shape:
        min_x = x if min_x > x else min_x
        min_y = y if min_y > y else min_y
    return tuple(sorted([(x - min_x, y - min_y) for x, y in shape]))


if __name__ == "__main__":
    # import doctest

    # doctest.run_docstring_examples(get_variations, globals())

    part_1(
        (
            [
                {(0, 1), (1, 2), (0, 0), (1, 1), (2, 0), (0, 2), (1, 0)},
                {(0, 1), (1, 2), (0, 0), (1, 1), (2, 0), (2, 2), (1, 0)},
                {(0, 1), (1, 2), (2, 1), (1, 1), (2, 0), (0, 2), (1, 0)},
                {(0, 1), (1, 2), (2, 1), (0, 0), (1, 1), (0, 2), (1, 0)},
                {(0, 1), (1, 2), (0, 0), (2, 0), (0, 2), (2, 2), (1, 0)},
                {(1, 2), (0, 0), (1, 1), (2, 0), (0, 2), (2, 2), (1, 0)},
            ],
            [
                ((4, 4), (0, 0, 0, 0, 2, 0)),
                ((12, 5), (1, 0, 1, 0, 2, 2)),
                ((12, 5), (1, 0, 1, 0, 3, 2)),
            ],
        )
    )
