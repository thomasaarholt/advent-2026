from collections import Counter
from typing import Self

from advent_2026.solution import Solution

test = """rybryb"""


def get_next_unit(current_letter: str):
    repeating_unit = "roygbv"
    left, right = repeating_unit.split(current_letter)
    return current_letter + right + left + current_letter


class Day02(Solution):
    test = test

    def part_1(self, input: str) -> Self:
        distance = 0
        unit = get_next_unit("r")
        # print(unit)
        for i, target in enumerate(input.strip()):
            diff = unit.rfind(target)
            # print(i, diff, target)
            distance += diff
            unit = get_next_unit(target)
            # print(i, unit)

        print(distance)
        return self

    def part_2(self, input: str) -> Self:
        input = input.strip()
        counter = Counter(input)
        unit = get_next_unit("r")
        distance = 0
        i = -1
        while True:
            i += 1
            for letter in reversed(unit):
                if counter[letter]:
                    distance += unit.rfind(letter)
                    counter[letter] -= 1
                    unit = get_next_unit(letter)
                    break
            else:
                print(f"Broke out on {i=}")
                break
        print(f"{distance}")

        return self


if __name__ == "__main__":
    Day02().run()
