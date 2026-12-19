"""
Example 02: Subsets II - Handling Duplicate Elements (LeetCode 90)

Demonstrates:
1. Sorting input so identical elements sit adjacent.
2. Skipping duplicate choices at the same recursion level:
   `if i > start and nums[i] == nums[i - 1]: continue`
3. Contrasting naive duplicate output vs deduplicated backtracking.

Time Complexity: O(n * 2^n)
Space Complexity: O(n) auxiliary recursion stack.
"""

from typing import List


def subsets_with_dup(nums: List[int]) -> List[List[int]]:
    """LeetCode 90: Returns all unique subsets from an array with duplicates."""
    nums_sorted = sorted(nums)
    results: List[List[int]] = []
    path: List[int] = []

    def _backtrack(start: int) -> None:
        results.append(path[:])
        for i in range(start, len(nums_sorted)):
            # Skip duplicate values only at the same tree depth (i > start)
            if i > start and nums_sorted[i] == nums_sorted[i - 1]:
                continue
            path.append(nums_sorted[i])
            _backtrack(i + 1)
            path.pop()

    _backtrack(0)
    return results


def main() -> None:
    print("=" * 60)
    print("Subsets II: Unique Subsets with Duplicates (LeetCode 90)")
    print("=" * 60)

    for sample in [[1, 2, 2], [4, 4, 4, 1, 4]]:
        unique_subsets = subsets_with_dup(sample)
        print(f"\nInput: {sample}")
        print(f"Unique Subset Count: {len(unique_subsets)}")
        if len(unique_subsets) <= 12:
            print("Subsets:", unique_subsets)


if __name__ == "__main__":
    main()
