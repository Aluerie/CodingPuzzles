"""Find, download and read Advent of Code puzzle inputs."""

from __future__ import annotations

import os
import urllib.request
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
INPUTS = ROOT / "inputs" / "aoc"

# Settings come from `.env` in the repo root; variables already set in the environment win.
load_dotenv(ROOT / ".env")
USER_AGENT = os.environ.get("AOC_USER_AGENT") or "CodingPuzzles input fetcher (urllib)"


def input_path(year: int, day: int) -> Path:
    """Return where the puzzle input for ``year``/``day`` is stored."""
    return INPUTS / str(year) / f"{day:02}.txt"


def fetch_input(year: int, day: int) -> Path:
    """Download the puzzle input once, using the session cookie in ``AOC_SESSION``, and return its path."""
    path = input_path(year, day)
    if path.exists():
        return path
    session = os.environ.get("AOC_SESSION")
    if not session:
        msg = "Set AOC_SESSION in .env to your adventofcode.com session cookie to download inputs."
        raise RuntimeError(msg)
    request = urllib.request.Request(
        f"https://adventofcode.com/{year}/day/{day}/input",
        headers={"Cookie": f"session={session}", "User-Agent": USER_AGENT},
    )
    with urllib.request.urlopen(request) as response:  # ruff: ignore[suspicious-url-open-usage] - fixed https URL
        data = response.read()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return path


def load_input(year: int, day: int) -> str:
    """Return the puzzle input for ``year``/``day``, downloading it first if needed."""
    return fetch_input(year, day).read_text(encoding="utf-8")
