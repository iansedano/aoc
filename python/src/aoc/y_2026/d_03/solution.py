import itertools


def parse(puzzle_input):
    lines = puzzle_input.splitlines()

    return (
        {
            (x, y)
            for y, line in enumerate(lines)
            for x, char in enumerate(line)
            if char == "#"
        },
        len(lines[0]),
        len(lines),
    )


def part_1(parsed_input):
    trees, x_size, y_size = parsed_input
    print(x_size, y_size)

    squares = 0
    for square_size, x, y in itertools.product(
        range(1, x_size + 1), range(x_size), range(y_size)
    ):
        if x + square_size > x_size or y + square_size > y_size:
            continue

        square = {
            (x, y),
            (x + square_size, y),
            (x, y + square_size),
            (x + square_size, y + square_size),
        }

        if square < trees:
            squares += 1
    return squares


def part_2(parsed_input):
    trees, x_size, y_size = parsed_input
    print(x_size, y_size)

    squares = 0
    for square_size, x, y in itertools.product(
        range(1, x_size + 1), range(x_size), range(y_size)
    ):
        if x + square_size > x_size or y + square_size > y_size:
            continue

        gen_squares = generate_squares(x, y, square_size)

        for s in gen_squares:
            if s < trees:
                squares += 1
    return squares


def generate_squares(x, y, square_size):
    starting_square = [
        (x, y),
        (x + square_size, y),
        (x, y + square_size),
        (x + square_size, y + square_size),
    ]

    squares = [starting_square]

    for i in range(1, square_size):
        squares.append(
            [
                (starting_square[0][0] + i, starting_square[0][1]),
                (starting_square[1][0], starting_square[1][1] + i),
                (starting_square[2][0], starting_square[2][1] - i),
                (starting_square[3][0] - i, starting_square[3][1]),
            ]
        )

    return [set(s) for s in squares]

