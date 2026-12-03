from typing import Self

from advent_2026.solution import Solution

test = """
#####
#####
#####
#####
#####"""


def is_square(array: list[str], x: int, y: int, step: int) -> int:
    return int(
        array[y][x]
        == array[y + step][x]
        == array[y][x + step]
        == array[y + step][x + step]
        == "#"
    )


class Day03(Solution):
    test = test.strip()

    def part_1(self, input: str) -> Self:
        split_text = input.split()
        x_len, y_len = len(split_text[0]), len(split_text)

        squares = 0
        for y in range(y_len):
            for x in range(x_len):
                for step in range(1, min(y_len - y, x_len - x)):
                    # for xi in range(1, x_len - x):
                    square = is_square(split_text, x, y, step)
                    # if square:
                    # print(x, y, step)
                    squares += square
        print(squares)
        return self

    def part_2(self, input: str) -> Self:
        return self


if __name__ == "__main__":
    Day03().run_part_1()
    Day03().run()
