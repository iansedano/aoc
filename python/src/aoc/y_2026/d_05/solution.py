import itertools


def parse(puzzle_input):
    buttons = [b.strip().strip("[]") for b in puzzle_input.split(" ")]

    return buttons_to_funcs(buttons)


def buttons_to_funcs(buttons):
    o = set()
    for button in buttons:
        o.add(button_to_func(button))

    return o


def button_to_func(button):
    if button == "bksp":
        return bksp

    if button[0] == "*":
        return lambda num: num * int(button[1:])

    if button[0] == "/":
        return lambda num: num // int(button[1:])

    if "->" in button:
        return arrow_factory(*button.split("->"))

    if button == "oct":
        return lambda num: int(oct(num)[2:])

    return append_factory(button)


def bksp(num):
    s = str(num)
    if len(s) == 1:
        return 0

    return int(s[:-1])


def arrow_factory(f, t):
    def r(num):
        s = str(num)
        return int(s.replace(f, t))

    return r


def append_factory(button):
    def r(num):
        s = str(num)
        return int(s + button)

    return r


def part_1(parsed_input):
    funcs = parsed_input

    end_results = {0}

    for i in range(1, 4):
        for buttons in itertools.product(funcs, repeat=i):
            display = 0
            for button in buttons:
                display = button(display)

            end_results.add(display)

    print(end_results)
    return sum(end_results)


def part_2(parsed_input):
    funcs = parsed_input

    end_results = {0}
    explored = set()

    while to_explore := end_results - explored:
        for val in to_explore:
            for func in funcs:
                new_val = func(val)
                if len(str(new_val)) > 4:
                    continue
                end_results.add(new_val)

            explored.add(val)

    return sum(end_results)


if __name__ == "__main__":
    ...

