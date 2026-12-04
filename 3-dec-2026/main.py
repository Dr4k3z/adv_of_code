from functools import partial
from itertools import combinations
from pathlib import Path

from utils import benchmark_and_write, read_input

type Point = tuple[int, int]


def part1(data: list[list[str]]) -> None:
    points: set[Point] = {
        (x, y) for x, row in enumerate(data) for y, col in enumerate(row) if col == "#"
    }
    count = 0

    for x1, y1 in points:
        for x2, y2 in points:
            if y1 != y2 or x2 <= x1:
                continue

            d = x2 - x1

            if (x1, y1 + d) in points and (x2, y1 + d) in points:
                count += 1

    print(f"Number of squares: {count}")


def part2(data: list[list[str]]) -> None:
    points: set[Point] = {
        (x, y) for x, row in enumerate(data) for y, col in enumerate(row) if col == "#"
    }
    count = 0

    for (x1, y1), (x2, y2) in combinations(points, 2):
        dx, dy = x2 - x1, y2 - y1

        # Discard squares with noninteger vertices
        if (dx - dy) % 2:
            continue

        sx, sy = x1 + x2, y1 + y2

        c = ((sx - dy) // 2, (sy + dx) // 2)
        d = ((sx + dy) // 2, (sy - dx) // 2)

        if c in points and d in points:
            count += 1

    print(f"Number of squares: {count // 2}")


if __name__ == "__main__":
    day_dir = Path(__file__).resolve().parent
    data = read_input(str(day_dir / "input.txt"))
    data = [list(elem) for elem in data]

    benchmark_and_write(
        functions=(
            partial(part1, data),
            partial(part2, data),
        )
    )
