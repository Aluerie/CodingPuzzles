//! Shared helpers for the Advent of Code solutions in `src/bin`.

use std::path::{Path, PathBuf};

/// Returns where the puzzle input for `year`/`day` is stored.
///
/// # Panics
///
/// If this crate isn't two folders below the repo root, i.e. not at `rust/aoc`.
#[must_use]
pub fn input_path(year: u32, day: u32) -> PathBuf {
    let root = Path::new(env!("CARGO_MANIFEST_DIR"))
        .ancestors()
        .nth(2)
        .unwrap();
    root.join("inputs")
        .join("aoc")
        .join(year.to_string())
        .join(format!("{day:02}.txt"))
}

/// Reads the puzzle input for `year`/`day`.
///
/// # Panics
///
/// If the input hasn't been downloaded yet; the message says how to download it.
#[must_use]
pub fn input(year: u32, day: u32) -> String {
    let path = input_path(year, day);
    std::fs::read_to_string(&path).unwrap_or_else(|_| {
        panic!(
            "no input at {}, download it with `uv run aoc fetch {} {day}`",
            path.display(),
            year % 100
        )
    })
}
