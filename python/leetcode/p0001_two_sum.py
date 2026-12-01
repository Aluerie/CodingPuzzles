"""1. Two Sum: https://leetcode.com/problems/two-sum/."""

from __future__ import annotations


def two_sum(nums: list[int], target: int) -> list[int]:
    """Return the indices of the two numbers that add up to ``target``, in one pass with a hash map."""
    seen: dict[int, int] = {}
    for i, num in enumerate(nums):
        if (j := seen.get(target - num)) is not None:
            return [j, i]
        seen[num] = i
    return []


def test_examples() -> None:
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
