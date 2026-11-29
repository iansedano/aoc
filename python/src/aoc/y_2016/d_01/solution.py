from aoc.tools import vector
from aoc.tools.neighbors import NORTH


def parse(puzzle_input):
    instructions = [d.strip() for d in puzzle_input.split(",")]
    return [(i[0], int(i[1:])) for i in instructions]


def part_1(parsed_input):
    direction = NORTH
    position = vector.Vec2(0, 0)
    for i in parsed_input:
        if i[0] == "R":
            direction = vector.Vec2(-direction[1], direction[0])
        else:
            direction = vector.Vec2(direction[1], -direction[0])
        offset = direction * i[1]
        position = position + offset

    return abs(position[0]) + abs(position[1])


def part_2(parsed_input):
    direction = NORTH
    position = vector.Vec2(0, 0)
    path = set([position])
    print(path)
    for i in parsed_input:
        if i[0] == "R":
            direction = vector.Vec2(-direction[1], direction[0])
        else:
            direction = vector.Vec2(direction[1], -direction[0])

        for j in range(i[1]):
            offset = direction
            position = position + offset
            if position in path:
                return abs(position[0]) + abs(position[1])
            path.add(position)

    return abs(position[0]) + abs(position[1])


if __name__ == "__main__":
    ...

