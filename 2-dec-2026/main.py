from enum import StrEnum
from functools import partial
from pathlib import Path

from utils import benchmark_and_write, read_input


class Color(StrEnum):
    RED = "r"
    ORANGE = "o"
    YELLOW = "y"
    GREEN = "g"
    BLUE = "b"
    VIOLET = "v"


WAYPOINT_MAP = {
    Color.RED: [Color.ORANGE, Color.YELLOW, Color.GREEN, Color.BLUE, Color.VIOLET, Color.RED],
    Color.ORANGE: [Color.YELLOW, Color.GREEN, Color.BLUE, Color.VIOLET, Color.RED, Color.ORANGE],
    Color.YELLOW: [Color.GREEN, Color.BLUE, Color.VIOLET, Color.RED, Color.ORANGE, Color.YELLOW],
    Color.GREEN: [Color.BLUE, Color.VIOLET, Color.RED, Color.ORANGE, Color.YELLOW, Color.GREEN],
    Color.BLUE: [Color.VIOLET, Color.RED, Color.ORANGE, Color.YELLOW, Color.GREEN, Color.BLUE],
    Color.VIOLET: [Color.RED, Color.ORANGE, Color.YELLOW, Color.GREEN, Color.BLUE, Color.VIOLET],
}


def part1(data: str) -> None:
    program = [Color(elem) for elem in data]
    current_color = Color.RED
    current_idx = 0

    for command in program:
        idx = WAYPOINT_MAP[current_color].index(command) + 1
        current_idx += idx
        current_color = command

    print(f"Distance traveled: {current_idx}")


def part2(data: str) -> None:
    program = [Color(elem) for elem in data]
    current_color = Color.RED
    current_idx = 0

    distances = {key: WAYPOINT_MAP[current_color].index(key) + 1 for key in program}

    while distances:
        max_distance_color = max(distances, key=lambda x: distances[x])
        current_idx += distances[max_distance_color]

        current_color = max_distance_color
        program.remove(max_distance_color)

        distances = {key: WAYPOINT_MAP[current_color].index(key) + 1 for key in program}

    print(f"Distance travelled: {current_idx}")


if __name__ == "__main__":
    day_dir = Path(__file__).resolve().parent
    data = read_input(str(day_dir / "input.txt"))[0]

    benchmark_and_write(
        functions=(
            partial(part1, data),
            partial(part2, data),
        ),
    )
