import collections


def parse(puzzle_input):
    lines = [line for line in puzzle_input.splitlines()]
    adjacency = {}
    for line in lines:
        k, v = line.split("-")
        adjacency[int(k)] = [int(l) for l in v.split(",")]
    return fill_adjancency_gaps(adjacency)


def fill_adjancency_gaps(manual):
    full_adjacency = collections.defaultdict(set)

    for k, v in manual.items():
        for i in v:
            full_adjacency[k].add(i)
            full_adjacency[i].add(k)

    return full_adjacency


def part_1(parsed_input):
    """
    Two ways to go about it once adjencency is completed
    - map onto coordinate space
    - reverse bfs from corners
    """
    full_map = parsed_input
    corners, edges, inner = [], [], []

    for k, v in full_map.items():
        if len(v) == 2:
            corners.append(k)
            continue
        if len(v) == 3:
            edges.append(k)
            continue
        inner.append(k)

    # go from two corners and meet in the middle

    starting_points = corners[:2]

    # iteration

    def crawl(starting_point):
        current = {starting_point}
        path = {starting_point}
        while True:
            if len(current) == 1:
                point = list(current)[0]
                current = full_map[point] - path
                path = path | currenaot
                continue

            if len(current) == 2:
                a, b = tuple(current)
                current = (full_map[a] & full_map[b]) - path
                path = path | current
                yield current

    a = crawl(starting_points[0])
    b = crawl(starting_points[1])

    while (x := next(a)) != next(b):
        continue

    return next(iter(x))


def part_2(parsed_input):
    """
    If I had done part 1 with mapping onto coordinate space, this might have been easier. But only if I had done it in a very organized fashion!
    """
    full_map = parsed_input

    grid = {}

    grid[(47, 30)] = 1
    grid[(29, 59)] = 2
    grid[(56, 35)] = 3


if __name__ == "__main__":
    ...

