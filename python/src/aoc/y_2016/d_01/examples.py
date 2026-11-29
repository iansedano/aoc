from collections import namedtuple
from textwrap import dedent

Example = namedtuple("Example", ["input", "part_1", "part_2"])

examples = [
    (
        dedent(
            """\
        R2, L3
        """
        ),
        5,
        None,
    ),
    (
        dedent(
            """\
        R2, R2, R2
        """
        ),
        2,
        None,
    ),
    (
        dedent(
            """\
        R5, L5, R5, R3
        """
        ),
        12,
        None,
    ),
    (
        dedent(
            """\
        R8, R4, R4, R8
        """
        ),
        None,
        4,
    ),
]

