from collections import namedtuple
from textwrap import dedent

Example = namedtuple("Example", ["input", "part_1", "part_2"])

examples = [
    (
        dedent(
            """\
        #.#.#
        .....
        #.#.#
        .....
        #.#.# 
        """
        ),
        5,
        6,
    ),
    (
        dedent(
            """\
        #####
        #####
        #####
        #####
        #####
        """
        ),
        30,
        None,
    ),
    (
        dedent(
            """\
        #######
        #######
        #######
        #######
        #######
        #######
        #######
        """
        ),
        None,
        196,
    ),
]

