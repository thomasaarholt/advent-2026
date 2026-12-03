import pathlib
from abc import abstractmethod
from typing import Self, final

from advent_2026.utils import elapsed


class Solution:
    test: str
    data: str

    def __init__(self):
        self.data = (
            (pathlib.Path("inputs") / (self.__class__.__name__.lower() + ".txt"))
            .read_text()
            .strip()
        )

    @final
    def run(self) -> Self:
        with elapsed("Part 1"):
            self.run_part_1(test=False)
        with elapsed("Part 2"):
            self.run_part_2(test=False)
        return self

    @final
    def run_part_1(self, test: bool = True) -> Self:
        return self.part_1(self.test if test else self.data)

    @final
    def run_part_2(self, test: bool = True) -> Self:
        return self.part_2(self.test if test else self.data)

    @abstractmethod
    def part_1(self, input: str) -> Self: ...

    @abstractmethod
    def part_2(self, input: str) -> Self: ...
