//! Shared helpers for the Advent of Code solutions in `src/bin`.

use std::path::PathBuf;

/// Returns where the puzzle input for `year`/`day` is stored.
#[must_use]
pub fn input_path(year: u32, day: u32) -> PathBuf {
    PathBuf::from(env!("CARGO_MANIFEST_DIR"))
        .join("../../inputs/aoc")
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
            "no input at {}, download it with `uv run aoc fetch {year} {day}`",
            path.display()
        )
    })
}
