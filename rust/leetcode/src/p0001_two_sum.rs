//! 1. Two Sum: <https://leetcode.com/problems/two-sum/>.

use std::collections::HashMap;

/// Returns the indices of the two numbers that add up to `target`, in one pass with a hash map.
#[must_use]
pub fn two_sum(nums: &[i32], target: i32) -> Vec<usize> {
    let mut seen = HashMap::new();
    for (i, &num) in nums.iter().enumerate() {
        if let Some(&j) = seen.get(&(target - num)) {
            return vec![j, i];
        }
        seen.insert(num, i);
    }
    Vec::new()
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn examples() {
        assert_eq!(two_sum(&[2, 7, 11, 15], 9), [0, 1]);
        assert_eq!(two_sum(&[3, 2, 4], 6), [1, 2]);
        assert_eq!(two_sum(&[3, 3], 6), [0, 1]);
    }
}
