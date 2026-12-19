"""
Example 01: Power Set / Subsets (LeetCode 78) - Three Approaches

Demonstrates:
1. Backtracking (Pick / Skip decision tree).
2. Iterative cascading expansion.
3. Bitmask enumeration (for i in range(1 << n)).

Time Complexity: O(n * 2^n)
Space Complexity: O(n * 2^n) output (O(n) auxiliary stack for backtracking).
"""

from typing import List


def subsets_backtrack(nums: List[int]) -> List[List[int]]:
    """Generates all subsets using pick/skip recursion."""
    results: List[List[int]] = []
    path: List[int] = []

    def _dfs(idx: int) -> None:
        if idx == len(nums):
            results.append(path[:])
            return
        # Choice 1: exclude nums[idx]
        _dfs(idx + 1)
        # Choice 2: include nums[idx]
        path.append(nums[idx])
        _dfs(idx + 1)
        path.pop()

    _dfs(0)
    return results


def subsets_iterative(nums: List[int]) -> List[List[int]]:
    """Builds subsets iteratively by doubling the list for each element."""
    results: List[List[int]] = [[]]
    for num in nums:
        results += [curr + [num] for curr in results]
    return results


def subsets_bitmask(nums: List[int]) -> List[List[int]]:
    """Enumerates all 2^n subsets using bitmasks."""
    n = len(nums)
    results: List[List[int]] = []
    for mask in range(1 << n):
        subset = [nums[i] for i in range(n) if (mask >> i) & 1]
        results.append(subset)
    return results


def main() -> None:
    nums = [1, 2, 3]
    print("=" * 60)
    print(f"All Subsets (Power Set) of {nums} (expected 2^3 = 8)")
    print("=" * 60)

    print("1. Backtracking :", subsets_backtrack(nums))
    print("2. Iterative    :", subsets_iterative(nums))
    print("3. Bitmask      :", subsets_bitmask(nums))


if __name__ == "__main__":
    main()
