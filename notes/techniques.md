# 🧠 Techniques

Ideas worth remembering, grouped by technique. For each one: when to reach for it, the core trick, and 2–3 problems that use it.

## 🗺️ Hash map lookups

- **When:** "find a pair/complement", "have I seen this before".
- **Trick:** store what you've seen as you go, and look up the complement instead of a second loop: O(n) instead of O(n²).
- **Problems:** LeetCode 1 Two Sum ([py](../python/leetcode/p0001_two_sum.py), [rs](../rust/leetcode/src/p0001_two_sum.rs)).
