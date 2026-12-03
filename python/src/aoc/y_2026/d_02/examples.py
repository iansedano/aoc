from collections import namedtuple
from textwrap import dedent

Example = namedtuple("Example", ["input", "part_1", "part_2"])

examples = [
    (
        dedent(
            """\
        obbvb
        """
        ),
        16,
        None,
    ),
    (
        dedent(
            """\
        roygbv
        """
        ),
        11,
        None,
    ),
    (
        dedent(
            """\
        vbgyor
        """
        ),
        30,
        None,
    ),
    (
        dedent(
            """\
        vvvvvv
        """
        ),
        35,
        None,
    ),
    (
        dedent(
            """\
        vrvbvg
        """
        ),
        None,
        33,
    ),
    (
        dedent(
            """\
        groovyyoyo
        """
        ),
        None,
        55,
    ),
    (
        dedent(
            """\
        roygbvroygbvroygbv
        """
        ),
        None,
        103,
    ),
]

