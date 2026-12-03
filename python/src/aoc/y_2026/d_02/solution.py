import collections
import itertools


def parse(puzzle_input):
    return list(puzzle_input.strip())


def part_1(parsed_input):
    pattern = itertools.cycle("roygbv")
    next(pattern)

    def next_waypoint(target):
        steps = 0
        for c in pattern:
            steps += 1
            if c == target:
                return steps

    distance = 0
    for t in parsed_input:
        distance += next_waypoint(t)

    return distance


waypoints = "roygbv"


def next_best_letters(c):
    """
    >>> next_best_letters("r")
    'rvbgyo'
    >>> next_best_letters("g")
    'gyorvb'
    """
    idx = waypoints.index(c)
    return waypoints[idx] + (waypoints[idx + 1 :] + waypoints[:idx])[::-1]


def part_2(parsed_input):
    waypoints = "roygbv"
    pattern = itertools.cycle(waypoints)
    next(pattern)

    def next_waypoint(target):
        steps = 0
        for c in pattern:
            steps += 1
            if c == target:
                return steps

    counter = collections.Counter(parsed_input)

    def d_count(c):
        counter[c] = counter[c] - 1
        if counter[c] == 0:
            del counter[c]

    distance = 0
    current_letter = "r"
    while counter.total() != 0:
        next_best = next_best_letters(current_letter)
        print("current letter ", current_letter)
        print(next_best)
        for nb in next_best:
            if nb in counter:
                distance += next_waypoint(nb)
                current_letter = nb
                print(distance)
                d_count(nb)
                break

    return distance


if __name__ == "__main__":
    ...

