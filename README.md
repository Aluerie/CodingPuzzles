# 🧩 CodingPuzzles

My solutions to Advent of Code, LeetCode and other puzzles, in Python and Rust.

## 📁 Layout

```
python/aoc/y26/d01.py            # Advent of Code, Python
python/leetcode/p0001_two_sum.py # LeetCode, Python
rust/aoc/src/bin/y26d01.rs       # Advent of Code, Rust: one binary per day
rust/leetcode/src/p0001_*.rs     # LeetCode, Rust: one module per problem
rust/rustlings/                  # Rustlings exercises
notes/                           # techniques, clever solutions, services to try
inputs/                          # puzzle inputs, git-ignored
```

Each solution has tests built from the examples in the puzzle text.

## 🎄 Advent of Code

Puzzle inputs are personal and the AoC creator asks people not to share them, so they're git-ignored. To download them,
copy `.env.example` to `.env` and set `AOC_SESSION` to your `session` cookie: log in at adventofcode.com, press F12, and
copy the `session` value under Application (Edge/Chrome) or Storage (Firefox) → Cookies → `https://adventofcode.com`.

Files are named by the last two digits of the year: `y26/d01.py`, `y26d01.rs`.

Start a day, which creates the Python and Rust files from templates and downloads the input:

```powershell
uv run aoc new 26 1
```

### 📥 Getting inputs

`aoc new` only downloads the input if the day is already unlocked (midnight US Eastern, 05:00 UTC). If you create the
files before that, or the download fails, fetch the input later. Inputs already on disk are never downloaded again.

```powershell
uv run aoc fetch 26 1
```

Python solutions also download a missing input on their own when run. Rust solutions don't: they stop with a message
telling you to run `aoc fetch` first.

### ▶️ Running

```powershell
uv run python -m aoc.y26.d01
```

```powershell
cargo run --release --bin y26d01
```

## 🦀 Rustlings

[Rustlings](https://rustlings.rust-lang.org) is a set of small broken Rust programs to fix, in `rust/rustlings/`. Install it
once:

```powershell
cargo install rustlings --locked
```

Then start it from its folder. It watches the files, so it moves on to the next exercise as soon as you fix the
current one:

```powershell
cd D:\CODE\CodingPuzzles\rust\rustlings
```

```powershell
rustlings
```

Your progress is kept in `.rustlings-state.txt`, which is committed. The exercises don't compile until they're solved,
so `cargo test` and `cargo clippy` in the repo root skip this folder.

## 🧪 Tests

```powershell
uv run pytest
```

```powershell
cargo test
```
