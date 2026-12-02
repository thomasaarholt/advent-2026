import collections
import math
from pathlib import Path
from typing import Self

from advent_2026.solution import Solution
from advent_2026.utils import timed

test = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""


class Id(int): ...


def prod(most_common: list[tuple[Id, int]]) -> int:
    ids = [first for first, _second in most_common]
    return math.prod(ids)


class Day01(Solution):
    test = test

    def part_1(self, input: str) -> Self:
        data = input.splitlines()
        data = map(Id, data)
        most_common = collections.Counter(data).most_common(3)
        print(prod(most_common))
        return self

    @timed
    def part1_manual(self, input: str) -> Self:
        data = input.splitlines()
        data = map(Id, data)

        counts: dict[Id, int] = {}

        for entry in data:
            counts[entry] = counts.get(entry, 0) + 1
        top = sorted(counts, key=counts.__getitem__, reverse=True)

        product = 1
        for entry in top[:3]:
            product *= entry

        print(product)
        return self

    def part_2(self, input: str) -> Self:
        data = input.splitlines()
        data = map(Id, data)
        most_common = collections.Counter(data).most_common()[-3:]
        print(prod(most_common))
        return self


if __name__ == "__main__":
    Day01().run().part1_manual(data)
