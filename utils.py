import itertools
import time
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Any, Literal, overload


def execution_time(func: Callable[..., Any], n_samples: int = 10) -> float:
    if n_samples < 1:
        raise ValueError("n_samples must be positive")

    elapsed = 0.0
    for _ in range(n_samples):
        begin = time.perf_counter()
        func()
        elapsed += time.perf_counter() - begin

    return elapsed / n_samples


@overload
def read_input(filename: str = "input.txt", to_int: Literal[False] = False) -> list[str]: ...


@overload
def read_input(filename: str, to_int: Literal[True]) -> list[list[int]]: ...


@overload
def read_input(*, to_int: Literal[True]) -> list[list[int]]: ...


@overload
def read_input(filename: str = "input.txt", to_int: bool = False) -> list[str] | list[list[int]]: ...


def read_input(filename: str = "input.txt", to_int: bool = False) -> list[str] | list[list[int]]:
    with open(filename) as file:
        lines = [line.strip() for line in file]
    if to_int:
        return [[int(character) for character in line] for line in lines]
    return lines


def save_output(
    file_path: str | Path = "../README.md",
    new_row: Sequence[float] | None = None,
    *,
    day: str | None = None,
) -> None:
    """Write or replace a day's average timings in the README."""
    readme = Path(file_path)
    day = day if day is not None else Path.cwd().name
    timings = new_row if new_row is not None else (0.0, 0.0)
    columns = ["Day", *(f"Part {i} (s)" for i in range(1, len(timings) + 1))]
    header = "| " + " | ".join(columns) + " |"
    separator = "| " + " | ".join("---" for _ in columns) + " |"
    row = "| " + " | ".join([day, *(f"{value:.6f}" for value in timings)]) + " |"
    try:
        contents = readme.read_text(encoding="utf-8")
    except FileNotFoundError:
        contents = ""

    lines = contents.splitlines()
    for index, line in enumerate(lines[:-1]):
        if [cell.strip() for cell in line.strip().strip("|").split("|")] != columns:
            continue
        divider = lines[index + 1].strip()
        if not divider.startswith("|") or not all(
            cell.strip().strip(":").startswith("---") for cell in divider.strip("|").split("|")
        ):
            continue

        row_index = index + 2
        while row_index < len(lines) and lines[row_index].lstrip().startswith("|"):
            if lines[row_index].split("|")[1].strip() == day:
                lines[row_index] = row
                break
            row_index += 1
        else:
            lines.insert(row_index, row)
        readme.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return

    prefix = contents.rstrip("\n") + "\n\n" if contents.strip() else ""
    readme.write_text(f"{prefix}{header}\n{separator}\n{row}\n", encoding="utf-8")


def benchmark_and_write(
    functions: Sequence[Callable[..., Any]],
    n_samples: int = 10,
    filepath: Path | None = None,
    *,
    day: str | None = None,
) -> None:
    """Benchmark each part and record its mean runtime in seconds."""
    if filepath is None:
        filepath = Path(__file__).with_name("README.md")

    times = [execution_time(func, n_samples) for func in functions]
    save_output(filepath, times, day=day)


def plot_graph(G, path=None) -> None:
    import matplotlib.pyplot as plt
    import networkx as nx

    pos = {node: (node[0], -node[1]) for node in G.nodes()}
    nx.draw(
        G,
        pos,
        with_labels=True,
        node_size=20,
        node_color="lightblue",
        font_size=1,
        font_weight="bold",
    )

    if path:
        edges = list(itertools.pairwise(path))
        nx.draw_networkx_edges(G, pos, edgelist=edges, edge_color="r", width=5)

    plt.show()
