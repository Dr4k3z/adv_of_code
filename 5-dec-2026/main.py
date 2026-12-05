import re
from collections import deque
from collections.abc import Callable
from functools import partial
from itertools import product
from math import floor
from pathlib import Path

from utils import benchmark_and_write, read_input

type Operation = Callable[[int], int]


def parse_operation(token: str) -> Operation:
    if match := re.fullmatch(r"\[(\d+)\]", token):
        return partial(append_number, number=int(match[1]))

    if match := re.fullmatch(r"\[\*(\d+)\]", token):
        return partial(multiply_number, number=int(match[1]))

    if match := re.fullmatch(r"\[/(\d+)\]", token):
        return partial(divide_number, number=int(match[1]))

    if match := re.fullmatch(r"\[(\d+)->(\d+)\]", token):
        return partial(
            replace_number,
            old_number=int(match[1]),
            new_number=int(match[2]),
        )

    if token == "[oct]":
        return octal_representation

    if token == "[bksp]":
        return bksp

    raise ValueError(f"Unknown operation: {token}")


def append_number(screen: int, number: int) -> int:
    """
    [A]
    """

    if screen == 0:
        return number

    screen_as_list = list(str(screen))
    screen_as_list.append(str(number))

    return int("".join(screen_as_list))


def multiply_number(screen: int, number: int) -> int:
    """
    [*A]
    """

    return screen * number


def divide_number(screen: int, number: int) -> int:
    """
    [/A]
    """

    return floor(screen / number)


def replace_number(screen: int, old_number: int, new_number: int) -> int:
    """
    [A->B]
    """

    screen_as_list = list(str(screen))
    screen_as_list = [
        str(new_number) if elem == str(old_number) else elem for elem in screen_as_list
    ]

    return int("".join(screen_as_list))


def octal_representation(screen: int) -> int:
    """
    [oct]
    """

    return int(oct(screen)[2:])


def bksp(screen: int) -> int:
    """
    [bksp]
    """

    screen_as_list = list(str(screen))
    if len(screen_as_list) == 1:
        return 0

    screen_as_list.pop()
    return int("".join(screen_as_list))


def part1(data: str) -> None:
    tokens = data.split(" ")

    operations = list(map(parse_operation, tokens))

    reachable: set[int] = {0}
    for n in range(1, 4):
        for seq in product(operations, repeat=n):
            screen = 0

            for operation in seq:
                screen = operation(screen)

            reachable.add(screen)

    print(f"Total: {sum(reachable)}")


def part2(data: str) -> None:
    tokens = data.split(" ")
    operations = list(map(parse_operation, tokens))

    visited = {0}
    queue = deque([0])

    while queue:
        screen = queue.popleft()

        for operation in operations:
            result = operation(screen)

            if not 0 <= result <= 9999:
                continue

            if result in visited:
                continue

            visited.add(result)
            queue.append(result)

    count = sum(visited)
    print(f"Total: {count}")


if __name__ == "__main__":
    day_dir = Path(__file__).resolve().parent
    data = read_input(str(day_dir / "input.txt"))[0]

    benchmark_and_write(functions=(partial(part1, data), partial(part2, data)))
