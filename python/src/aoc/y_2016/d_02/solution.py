from aoc.tools import neighbors
from aoc.tools.vector import Vec2 as v


def parse(puzzle_input):
    instructions = [list(line) for line in puzzle_input.splitlines()]
    x = {
        "U": neighbors.NORTH,
        "R": neighbors.EAST,
        "D": neighbors.SOUTH,
        "L": neighbors.WEST,
    }
    return [[x[i] for i in i_s] for i_s in instructions]


def part_1(parsed_input):
    keypad_str = [
        "123",
        "456",
        "789",
    ]
    keypad = {
        v(x, y): button
        for y, row in enumerate(keypad_str)
        for x, button in enumerate(row)
    }

    position = v(1, 1)

    code = []

    for instruction_set in parsed_input:
        for instruction in instruction_set:
            possible_new_position = position + instruction
            if possible_new_position in keypad:
                position = possible_new_position
        code.append(keypad[position])

    return int("".join(str(i) for i in code))


def part_2(parsed_input):
    keypad_str = [
        "..1..",
        ".234.",
        "56789",
        ".ABC.",
        "..D..",
    ]
    keypad = {
        v(x, y): button
        for y, row in enumerate(keypad_str)
        for x, button in enumerate(row)
        if button != "."
    }

    position = v(0, 2)

    code = []

    for instruction_set in parsed_input:
        for instruction in instruction_set:
            possible_new_position = position + instruction
            if possible_new_position in keypad:
                position = possible_new_position
        code.append(keypad[position])

    return "".join(str(i) for i in code)


if __name__ == "__main__":
    ...

