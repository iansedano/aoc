import itertools
from pprint import pprint

import peek
from bitarray import bitarray

from aoc.tools.grid import create_grid_dict_from_string


def parse(puzzle_input):

    machines = [line.split(" ") for line in puzzle_input.splitlines()]

    diagrams = []
    for machine in machines:

        lights = bitarray(
            "".join("1" if c == "#" else "0" for c in machine[0].strip("[]"))
        )
        length = len(lights)
        print(length)
        joltage = [int(n) for n in machine[-1].strip("{}").split(",")]

        buttons = [
            set(int(b) for b in button.strip("()").split(","))
            for button in machine[1:-1]
        ]
        buttons = [
            bitarray(
                "".join("1" if i in button else "0" for i in range(length))
            )
            for button in buttons
        ]

        diagrams.append((lights, joltage, buttons))
    return diagrams


def part_1(parsed_input):
    max_lights = 0
    max_joltage = 0
    max_buttons = 0
    for lights_target, joltage, buttons in parsed_input:

        peek(lights_target)
        peek(buttons)

        max_lights = (
            len(lights_target)
            if len(lights_target) > max_lights
            else max_lights
        )
        max_joltage = (
            len(joltage) if len(joltage) > max_joltage else max_joltage
        )
        max_buttons = (
            len(buttons) if len(lights_target) > max_lights else max_lights
        )

    peek(max_lights)
    peek(max_joltage)
    peek(max_buttons)


def part_2(parsed_input):
    return


if __name__ == "__main__":
    parse(
        """[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}"""
    )

    part_1(
        [
            (
                bitarray("0110"),
                [3, 5, 4, 7],
                [
                    bitarray("0001"),
                    bitarray("0101"),
                    bitarray("0010"),
                    bitarray("0011"),
                    bitarray("1010"),
                    bitarray("1100"),
                ],
            ),
            (
                bitarray("00010"),
                [7, 5, 12, 7, 2],
                [
                    bitarray("10111"),
                    bitarray("00110"),
                    bitarray("10001"),
                    bitarray("11100"),
                    bitarray("01111"),
                ],
            ),
            (
                bitarray("011101"),
                [10, 11, 11, 5, 10, 5],
                [
                    bitarray("111110"),
                    bitarray("100110"),
                    bitarray("111011"),
                    bitarray("011000"),
                ],
            ),
        ]
    )
