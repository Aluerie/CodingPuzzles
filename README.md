# 🧩 CodingPuzzles

My solutions to Advent of Code, LeetCode and other puzzles, in Python and Rust.

## 📁 Layout

```
python/aoc/y2026/d01.py          # Advent of Code, Python
python/leetcode/p0001_two_sum.py # LeetCode, Python
rust/aoc/src/bin/y2026d01.rs     # Advent of Code, Rust: one binary per day
rust/leetcode/src/p0001_*.rs     # LeetCode, Rust: one module per problem
notes/                           # techniques and other people's clever solutions
inputs/                          # puzzle inputs, git-ignored
```

Each solution has tests built from the examples in the puzzle text.

## 🎄 Advent of Code

Puzzle inputs are personal and the AoC creator asks people not to share them, so they're git-ignored. To download them, set
`AOC_SESSION` to the `session` cookie from adventofcode.com.

Start a day, which creates the Python and Rust files from templates and downloads the input:

```powershell
uv run aoc new 2026 1
```

Run it:

```powershell
uv run python -m aoc.y2026.d01
```

```powershell
cargo run --release --bin y2026d01
```

## 🧪 Tests

```powershell
uv run pytest
```

```powershell
cargo test
```
