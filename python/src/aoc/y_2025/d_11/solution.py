import collections
from pprint import pprint

import peek

from aoc.tools.grid import create_grid_dict_from_string


def parse(puzzle_input):
    devices = [tuple(line.split(":")) for line in puzzle_input.splitlines()]
    return {device: outs.strip().split(" ") for device, outs in devices}


def part_1(parsed_input):
    graph = build_graph(parsed_input)

    table = {k: 0 for k in graph.keys()}
    table["you"] = 1
    current = graph["you"]["out"]

    while current:
        new_current = []
        for node in current:
            sum = 0
            for incoming in graph[node]["in"]:
                sum += table[incoming]
            table[node] = sum
            new_current.extend(graph[node]["out"])

        current = list(set(new_current))

    return table["out"]


def part_2(parsed_input):
    graph = build_graph(parsed_input)

    def get_number_paths(start, end):
        table = {k: 0 for k in graph.keys()}
        table[start] = 1
        current = graph[start]["out"]

        while current:
            new_current = []
            for node in current:
                sum = 0
                for incoming in graph[node]["in"]:
                    sum += table[incoming]
                table[node] = sum
                new_current.extend(graph[node]["out"])

            current = list(set(new_current))

        return table[end]

    svr_to_dac = get_number_paths("svr", "dac")
    svr_to_fft = get_number_paths("svr", "fft")
    dac_to_fft = get_number_paths("dac", "fft")
    fft_to_dac = get_number_paths("fft", "dac")
    dac_to_end = get_number_paths("dac", "out")
    fft_to_end = get_number_paths("fft", "out")

    return (svr_to_fft * fft_to_dac * dac_to_end) + (
        svr_to_dac * dac_to_fft * fft_to_end
    )


def build_graph(parsed_input):
    graph = {}

    for device, outs in parsed_input.items():
        if device not in graph:
            graph[device] = {"out": outs, "in": []}
        else:
            graph[device]["out"] = outs

        for out in outs:
            if out not in graph:
                graph[out] = {"out": [], "in": [device]}
            else:
                graph[out]["in"].append(device)

    return graph


if __name__ == "__main__":
    part_2(
        {
            "svr": ["aaa", "bbb"],
            "aaa": ["fft"],
            "fft": ["ccc"],
            "bbb": ["tty"],
            "tty": ["ccc"],
            "ccc": ["ddd", "eee"],
            "ddd": ["hub"],
            "hub": ["fff"],
            "eee": ["dac"],
            "dac": ["fff"],
            "fff": ["ggg", "hhh"],
            "ggg": ["out"],
            "hhh": ["out"],
        }
    )
