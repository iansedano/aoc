import functools
import itertools
from pprint import pprint

import peek
import plotly.graph_objects as go
from shapely.geometry import JOIN_STYLE, LineString, Polygon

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
    # visualize(parsed_input)

    sorted_rectangles = get_rectangles(parsed_input)

    bounding_segments = get_bounding_segments(parsed_input)

    def is_rectangle_tiled(a, b):

        if all(
            bounding_segments.contains(rect_segment)
            for rect_segment in get_perimeter(a, b)
        ):
            return True

        return False

    peek(len(sorted_rectangles))
    counter = 0
    for rect in sorted_rectangles:
        if counter % 50 == 0:
            print(counter)
        counter += 1
        if is_rectangle_tiled(rect[0], rect[1]):
            print(counter)
            return rect


FOUR_CORNERS = [(1, 1), (-1, 1), (-1, -1), (1, -1)]


def get_bounding_segments(points):
    poly = Polygon(points)
    expanded = poly.buffer(1, join_style=JOIN_STYLE.mitre)
    return expanded


def visualize(parsed_input):
    x_points = [p[0] for p in parsed_input]
    y_points = [p[1] for p in parsed_input]

    fig = go.Figure(
        data=go.Scattergl(
            x=x_points,
            y=y_points,
            mode="lines+markers",
            marker=dict(size=5, color="blue", opacity=0.8),
        )
    )
    fig.update_yaxes(scaleanchor="x", scaleratio=1)
    fig.show()


def do_line_segments_overlap(segment_a, segment_b):
    return LineString(segment_a).intersects(LineString(segment_b))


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
    """
    Segment = (direction tuple, constant in non moving direction, (start, end))
    """
    direction = get_direction(point_a, point_b)

    d_x, d_y = direction

    if d_x == 0:
        return direction, point_a[0], sorted([point_a[1], point_b[1]])
    return direction, point_a[1], sorted([point_a[0], point_b[0]])


def get_perimeter(point_a, point_b):
    ax, ay = point_a
    bx, by = point_b

    return [
        LineString([(ax, ay), (ax, by)]),
        LineString([(ax, by), (bx, by)]),
        LineString([(bx, by), (bx, ay)]),
        LineString([(bx, ay), (ax, ay)]),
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
