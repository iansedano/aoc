import argparse
import builtins
from contextlib import contextmanager
from datetime import date
from importlib import import_module
from pprint import pp

import peek
from aocd import get_data

from aoc.scaffold import scaffold
from aoc.tools.time_perf import time_perf

ACTIONS_NEEDING_DATA = {"solve", "parse", "input", "part1", "part2"}


def main():
    args = get_args()

    year, day_number = resolve_year_day(args.year, args.day)
    day = f"{day_number:02d}"

    if args.action == "scaffold":
        scaffold(day=day_number, year=year)
        return

    solution_module = import_module(f"aoc.y_{year}.d_{day}")

    if args.pretty_print:
        _print = pp
    else:
        _print = print

    data = None
    if args.action in ACTIONS_NEEDING_DATA:
        if args.data == "main":
            data = get_data(day=day_number, year=year)
        elif args.data == "example":
            examples = solution_module.examples
            if not 1 <= args.example <= len(examples):
                raise SystemExit(
                    f"No example {args.example} for {year} day {day_number} "
                    f"({len(examples)} available): try -a examples"
                )
            data = examples[args.example - 1][0]

    if args.action == "solve":
        parsed_data, parse_time = run(solution_module.parse, data, args.debug)

        _print(f"Parsed in {parse_time}")

        part_1, time_part_1 = run(
            solution_module.part_1, parsed_data, args.debug
        )
        _print(f"Part 1: {part_1} in {time_part_1}")

        part_2, time_part_2 = run(
            solution_module.part_2, parsed_data, args.debug
        )
        _print(f"Part 2: {part_2} in {time_part_2}")

    elif args.action == "parse":
        parsed_data, parse_time = run(solution_module.parse, data, args.debug)
        _print(parsed_data)
        _print(f"Parsed in {parse_time}")

    elif args.action == "examples":
        for i, (example_data, expected_1, expected_2) in enumerate(
            solution_module.examples, 1
        ):
            flag = " (placeholder, not filled in)" if is_placeholder(
                example_data, expected_1, expected_2
            ) else ""
            print(f"{"=" * 20} Example {i} {"=" * 20}{flag}")
            print(example_data)
            print(f"part_1: {expected_1}\tpart_2: {expected_2}")

    elif args.action == "input":
        _print(data)

    elif args.action == "part1":
        parsed_data, parse_time = run(solution_module.parse, data, args.debug)
        part_1, time_part_1 = run(
            solution_module.part_1, parsed_data, args.debug
        )
        _print(f"Part 1: {part_1} in {time_part_1}")

    elif args.action == "part2":
        parsed_data, parse_time = run(solution_module.parse, data, args.debug)
        part_2, time_part_2 = run(
            solution_module.part_2, parsed_data, args.debug
        )
        _print(f"Part 2: {part_2} in {time_part_2}")

    elif args.action == "test":
        for i, (data, expected_1, expected_2) in enumerate(
            solution_module.examples, 1
        ):
            print(f"{"=" * 20} Test {i} {"=" * 20}")

            if is_placeholder(data, expected_1, expected_2):
                print("(skipped: placeholder example, not filled in)")
                continue

            print(data)

            parsed_data, parse_time = run(
                solution_module.parse, data, args.debug
            )
            _print(f"Parsed in {parse_time}")

            try:
                part_1, time_part_1 = run(
                    solution_module.part_1, parsed_data, args.debug
                )

                if expected_1 is None:
                    print(f"Part 1: {part_1} in {time_part_1} (no expected answer)")
                elif part_1 == expected_1:
                    print(f"Part 1: ✅ in {time_part_1}")
                else:
                    print(f"Part 1: ❌ in {time_part_1}")
                    print(f"Expected: {expected_1}")
                    print(f"Got: {part_1}")
            except Exception as exc:
                if args.debug:
                    raise
                print(f"Part 1: ❌ {type(exc).__name__}: {exc}")

            try:
                part_2, time_part_2 = run(
                    solution_module.part_2, parsed_data, args.debug
                )
                if expected_2 is None:
                    print(f"Part 2: {part_2} in {time_part_2} (no expected answer)")
                elif part_2 == expected_2:
                    print(f"Part 2: ✅ in {time_part_2}")
                else:
                    print(f"Part 2: ❌ in {time_part_2}")
                    print(f"Expected: {expected_2}")
                    print(f"Got: {part_2}")
            except Exception as exc:
                if args.debug:
                    raise
                print(f"Part 2: ❌ {type(exc).__name__}: {exc}")


def is_placeholder(example_data, expected_1, expected_2):
    return (
        example_data.strip() == "..."
        and expected_1 is None
        and expected_2 is None
    )


def resolve_year_day(year: int | None, day: int | None) -> tuple[int, int]:
    today = date.today()

    if year is None:
        if today.month != 12:
            raise SystemExit(
                "Pass YEAR and DAY, e.g. `iaoc 2026 5` "
                "(defaults only apply in December)"
            )
        return today.year, today.day

    if day is None:
        return today.year, year

    return year, day


def get_args():
    parser = argparse.ArgumentParser()

    parser.add_argument("year", type=int, nargs="?")
    parser.add_argument("day", type=int, nargs="?")

    parser.add_argument(
        "-a",
        "--action",
        default="solve",
        required=False,
        choices=[
            "solve",
            "parse",
            "input",
            "examples",
            "test",
            "part1",
            "part2",
            "scaffold",
        ],
    )

    parser.add_argument(
        "-d",
        "--data",
        default="main",
        required=False,
        choices=["main", "example"],
    )

    parser.add_argument(
        "-e",
        "--example",
        default=1,
        type=int,
        required=False,
    )

    parser.add_argument(
        "-p",
        "--pretty-print",
        required=False,
        default=False,
        action="store_true",
    )

    parser.add_argument(
        "--debug",
        required=False,
        default=False,
        action="store_true",
    )

    return parser.parse_args()


@contextmanager
def suppress_print():
    original_print = builtins.print
    try:
        builtins.print = lambda *args, **kwargs: None  # Override with no-op
        peek.enabled = False
        yield
    finally:
        builtins.print = original_print
        peek.enabled = True


def run(func, data, debug=False):
    if not debug:
        with suppress_print():
            return time_perf(func, data)
    else:
        return time_perf(func, data)


if __name__ == "__main__":
    main()
