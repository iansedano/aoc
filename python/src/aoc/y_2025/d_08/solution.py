import collections
import itertools
import math


def parse(puzzle_input):
    return [
        tuple(int(x) for x in line.split(","))
        for line in puzzle_input.splitlines()
    ]


def part_1(parsed_input):
    closest = get_sorted_distances(parsed_input)[0:1000]
    circuits = DisjointSet(parsed_input)

    for a, b, _ in closest:
        circuits.connect(a, b)

    top_three = circuits.get_top_three_circuits()
    return math.prod(t[1] for t in top_three)


def part_2(parsed_input):
    closest = get_sorted_distances(parsed_input)
    circuits = DisjointSet(parsed_input)

    for a, b, _ in closest:
        circuits.connect(a, b)
        if circuits.get_number_of_circuits() == 1:
            return a[0] * b[0]


def get_sorted_distances(points):
    map = collections.defaultdict(dict)

    for a, b in itertools.product(points, repeat=2):
        if a == b:
            continue
        if a in map[b]:
            continue
        map[a][b] = distance(a, b)

    pairs = []

    for a in map.keys():
        for b, dist in map[a].items():
            pairs.append((a, b, dist))

    return sorted(pairs, key=lambda x: x[2])


def distance(a, b):

    x = (a[0] - b[0]) ** 2
    y = (a[1] - b[1]) ** 2
    z = (a[2] - b[2]) ** 2

    return math.sqrt(x + y + z)


class DisjointSet:
    def __init__(self, iterable):
        self._parent = {i: (i, 1) for i in iterable}

    def _find(self, item):
        current = item

        chain = [current]
        while True:
            parent = self._parent[current][0]
            if parent == current:
                self._compress(chain, parent)
                return current

            chain.append(parent)
            current = parent

    def _compress(self, chain, parent):
        for c in chain:
            size = self._parent[c][1]
            self._parent[c] = (parent, size)

    def get_top_three_circuits(self):
        return list(
            reversed(sorted(self._parent.values(), key=lambda x: x[1]))
        )[0:3]

    def get_number_of_circuits(self):
        return len({val[0] for k, val in self._parent.items() if k == val[0]})

    def connect(self, a, b):
        parent_a = self._find(a)
        parent_b = self._find(b)

        if parent_a != parent_b:
            self._join(parent_a, parent_b)

    def _join(self, parent_a, parent_b):
        size_a, size_b = self._parent[parent_a][1], self._parent[parent_b][1]

        if size_a > size_b:
            self._parent[parent_b] = (parent_a, size_b)
            self._parent[parent_a] = (parent_a, size_a + size_b)
        else:
            self._parent[parent_a] = (parent_b, size_a)
            self._parent[parent_b] = (parent_b, size_a + size_b)
