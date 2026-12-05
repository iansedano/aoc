import itertools
from collections import defaultdict

COLORS = ["r", "o", "y", "g", "b", "v"]


def parse(puzzle_input):
    return [line for line in puzzle_input.splitlines()]


def min_seq(barcode):
    """
    >>> min_seq(["o", None, None, "v", None, None, None, "y"])
    5
    """

    if all(c is None for c in barcode):
        return 1

    chars = set(c for c in barcode if c is not None)

    if len(chars) == 1:
        return 1

    chars = list(chars)

    for i in range(len(chars), len(barcode) + 1):
        group = defaultdict(set)

        for j, c in enumerate(barcode):
            if c is None:
                continue
            group[j % i].add(c)

        if any(len(s) > 1 for s in group.values()):
            continue

        return i


def part_1(parsed_input):
    barcodes = [[c if c != "?" else None for c in code] for code in parsed_input]

    return sum(min_seq(code) for code in barcodes)


def part_2(parsed_input):
    barcodes = [[c if c != "?" else None for c in code] for code in parsed_input]
    print(barcodes)
    barcode = list(itertools.chain(*barcodes))
    return min_seq(barcode)


if __name__ == "__main__":
    ...

