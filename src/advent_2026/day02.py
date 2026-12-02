import math
from typing import Self

from advent_2026.solution import Solution

test = """"""


class Id(int): ...


def prod(most_common: list[tuple[Id, int]]) -> int:
    ids = [first for first, _second in most_common]
    return math.prod(ids)


class Day02(Solution):
    test = test

    def part_1(self, input: str) -> Self:
        return self

    def part_2(self, input: str) -> Self:
        return self


if __name__ == "__main__":
    Day02().run()
