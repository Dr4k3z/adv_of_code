from collections import Counter
from functools import partial
from pathlib import Path

from utils import benchmark_and_write, read_input


def part1(data: list[int]) -> None:
    counter = Counter(data)
    ids = sorted(counter, key=lambda x: counter[x], reverse=True)
    print("Part 1: ", ids[0] * ids[1] * ids[2])


def part2(data: list[int]) -> None:
    counter = Counter(data)
    ids = sorted(counter, key=lambda x: counter[x])
    print("Part 2: ", ids[0] * ids[1] * ids[2])


if __name__ == "__main__":
    day_dir = Path(__file__).resolve().parent
    data = read_input(str(day_dir / "input.txt"))
    data = list(map(int, data))

    part1(data)
    part2(data)

    benchmark_and_write((partial(part1, data), partial(part2, data)), day=day_dir.name)
