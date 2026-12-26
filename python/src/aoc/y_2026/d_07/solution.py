from matplotlib import pyplot as plt


def parse(puzzle_input):
    lines = puzzle_input.strip().splitlines()

    is_at_lines = list(filter(lambda l: "is at" in l, lines))
    is_between_lines = list(filter(lambda l: "is between" in l, lines))
    from_lines = list(filter(lambda l: "from" in l, lines))

    grid = {}

    for line in is_at_lines:
        name, _, _, coord = line.split(" ")
        grid[name] = tuple(int(i) for i in coord.split(","))

    # finish parsing
    temp = []
    for line in from_lines:
        name, _, delta, _, origin = line.split(" ")
        temp.append((name, tuple(int(i) for i in delta.split(",")), origin))
    from_lines = list(temp)

    temp = []
    for line in is_between_lines:
        name, _, _, a, _, b = line.split(" ")
        temp.append((name, a, b))
    is_between_lines = list(temp)

    processing = True
    while processing:
        processed = False
        for line in from_lines:
            name, delta, origin = line
            if name in grid:
                continue
            if origin not in grid:
                continue
            processed = True
            grid[name] = (grid[origin][0] + delta[0], grid[origin][1] + delta[1])

        for line in is_between_lines:
            name, a, b = line
            if name in grid:
                continue
            if a not in grid or b not in grid:
                continue
            processed = True
            diff = (grid[a][0] - grid[b][0], grid[a][1] - grid[b][1])
            mid_point = (grid[a][0] - diff[0] // 2, grid[a][1] - diff[1] // 2)
            grid[name] = mid_point

        processing = processed

    return grid


def part_1(parsed_input):
    return str(parsed_input["SHOVEL"]).replace(" ", "").strip("()")


def part_2(parsed_input):
    print(parsed_input)

    xs, ys = [], []
    for coord in parsed_input.values():
        xs.append(coord[0])
        ys.append(coord[1])

    plt.scatter(xs, ys)
    plt.show()


if __name__ == "__main__":
    ...

