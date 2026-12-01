"""Command line helper: start a new Advent of Code day or download its input.

``uv run aoc new 26 1`` creates the Python and Rust solution files for that day from templates and
downloads the input if ``AOC_SESSION`` is set. ``uv run aoc fetch 26 1`` only downloads the input.
"""

from __future__ import annotations

import argparse
import os
import sys
from urllib.error import HTTPError
lazy from pathlib import Path

from aoc import ROOT, fetch_input

PYTHON_TEMPLATE = '''\
"""Advent of Code {year}, day {day}: https://adventofcode.com/{year}/day/{day}."""

from __future__ import annotations

from aoc import load_input

EXAMPLE = """\\
"""


def part1(data: str) -> int:
    return 0


def part2(data: str) -> int:
    return 0


def test_part1() -> None:
    assert part1(EXAMPLE) == 0


def test_part2() -> None:
    assert part2(EXAMPLE) == 0


if __name__ == "__main__":
    data = load_input({year}, {day})
    print(f"Part 1: {{part1(data)}}")
    print(f"Part 2: {{part2(data)}}")
'''

RUST_TEMPLATE = """\
//! Advent of Code {year}, day {day}: <https://adventofcode.com/{year}/day/{day}>.

fn part1(input: &str) -> u64 {{
    let _ = input;
    0
}}

fn part2(input: &str) -> u64 {{
    let _ = input;
    0
}}

fn main() {{
    let input = aoc::input({year}, {day});
    println!("Part 1: {{}}", part1(&input));
    println!("Part 2: {{}}", part2(&input));
}}

#[cfg(test)]
mod tests {{
    use super::*;

    const EXAMPLE: &str = "\\
";

    #[test]
    #[ignore = "fill in EXAMPLE and the expected answer"]
    fn part1_example() {{
        assert_eq!(part1(EXAMPLE), 0);
    }}

    #[test]
    #[ignore = "fill in EXAMPLE and the expected answer"]
    fn part2_example() {{
        assert_eq!(part2(EXAMPLE), 0);
    }}
}}
"""


def write_new(path: Path, content: str) -> None:
    """Write ``content`` to ``path`` with LF endings, unless the file already exists."""
    if path.exists():
        print(f"exists  {path.relative_to(ROOT)}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content.encode())
    print(f"created {path.relative_to(ROOT)}")


def new(year: int, day: int) -> None:
    """Create the Python and Rust files for a day and try to download its input.

    Files are named by the last two digits of the year, e.g. ``y26/d01.py`` and ``y26d01.rs`` for 2026.
    """
    short = f"y{year % 100:02}"
    year_dir = ROOT / "python" / "aoc" / short
    write_new(year_dir / "__init__.py", "")
    write_new(year_dir / f"d{day:02}.py", PYTHON_TEMPLATE.format(year=year, day=day))
    write_new(ROOT / "rust" / "aoc" / "src" / "bin" / f"{short}d{day:02}.rs", RUST_TEMPLATE.format(year=year, day=day))
    if os.environ.get("AOC_SESSION"):
        fetch(year, day)
    else:
        print("AOC_SESSION is not set in .env, so the input was not downloaded.")


def fetch(year: int, day: int) -> None:
    """Download a day's input and say where it went."""
    try:
        path = fetch_input(year, day)
    except HTTPError as error:
        print(f"Could not download {year} day {day}: HTTP {error.code} (not unlocked yet, or the session expired?)")
        return
    print(f"input   {path.relative_to(ROOT)}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("command", choices=["new", "fetch"])
    parser.add_argument("year", type=int, help="full or two-digit year, e.g. 2026 or 26")
    parser.add_argument("day", type=int)
    args = parser.parse_args()
    year = args.year + 2000 if args.year < 100 else args.year
    {"new": new, "fetch": fetch}[args.command](year, args.day)
    return 0


if __name__ == "__main__":
    sys.exit(main())
