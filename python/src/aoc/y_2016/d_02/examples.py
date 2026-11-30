from collections import namedtuple
from textwrap import dedent

Example = namedtuple("Example", ["input", "part_1", "part_2"])

examples = [
    (
        dedent(
            """\
        ULL
        RRDDD
        LURDL
        UUUUD
        """
        ),
        1985,
        "5DB3",
    ),
    (
        dedent(
            """\
        ...
        """
        ),
        None,
        None,
    ),
]

