from __future__ import annotations

from enum import StrEnum
from functools import partial
from pathlib import Path
from typing import override

from utils import benchmark_and_write, read_input


class Color(StrEnum):
    RED = "r"
    ORANGE = "o"
    YELLOW = "y"
    GREEN = "g"
    BLUE = "b"
    VIOLET = "v"
    UNKNOWN = "?"

    @override
    def __repr__(self):
        return self.value

    @override
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Color):
            return NotImplemented

        return self is Color.UNKNOWN or other is Color.UNKNOWN or self is other


def is_valid_pattern(
    length: int,
    sequence: tuple[Color, ...],
) -> bool:
    pattern = [Color.UNKNOWN] * length

    for i, color in enumerate(sequence):
        j = i % length

        if color is Color.UNKNOWN:
            continue

        if pattern[j] is Color.UNKNOWN:
            pattern[j] = color
        elif pattern[j] != color:
            return False

    return True


def smallest_repeating_pattern(sequence: tuple[Color, ...]) -> int:
    N = len(sequence)

    for length in range(1, N + 1):
        if is_valid_pattern(length, sequence):
            return length

    return N


def part1(input: list[str]) -> None:
    data = [tuple(Color(elem) for elem in row) for row in input]

    count = 0
    for row in data:
        count += smallest_repeating_pattern(sequence=row)

    print(f"Part 1 - Result: {count}")


def part2(input: list[str]) -> None:
    data = tuple(Color(elem) for row in input for elem in row)
    count = smallest_repeating_pattern(sequence=data)

    print(f"Part 2 - Result: {count}")


if __name__ == "__main__":
    day_dir = Path(__file__).resolve().parent
    data = read_input(str(day_dir / "input.txt"))

    part1(data)
    part2(data)

    benchmark_and_write(
        functions=(
            partial(part1, data),
            partial(part2, data),
        )
    )
