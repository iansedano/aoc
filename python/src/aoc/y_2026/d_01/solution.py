from collections import Counter
from math import prod


def parse(puzzle_input):
    return [int(line) for line in puzzle_input.splitlines()]


def part_1(parsed_input):
    counter = Counter(parsed_input)
    return prod(c[0] for c in counter.most_common(3))


def part_2(parsed_input):
    counter = Counter(parsed_input)
    sorted_elements = sorted(counter.items(), key=lambda x: x[1])
    return prod(e[0] for e in sorted_elements[0:3])

