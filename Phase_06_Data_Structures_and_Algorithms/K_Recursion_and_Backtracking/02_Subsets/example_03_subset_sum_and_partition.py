"""
Example 03: Subset Sum & Partition Equal Subset Sum (Backtracking with Pruning)

Demonstrates:
1. Finding all unique subsets whose elements sum to a target value.
2. Pruning sorted branches immediately once `current_sum + nums[i] > target`.
3. Counting subsets matching a target sum (foundation for 0/1 Knapsack DP).

Time Complexity: O(2^n) worst case (significantly faster with sorting + pruning).
Space Complexity: O(n) recursion stack.
"""

from typing import List


def find_subsets_with_sum(nums: List[int], target: int) -> List[List[int]]:
    """Returns all unique subsets of non-negative integers summing to target."""
    arr = sorted(nums)
    results: List[List[int]] = []
    path: List[int] = []

    def _backtrack(start: int, remaining: int) -> None:
        if remaining == 0:
            results.append(path[:])
            return

        for i in range(start, len(arr)):
            if i > start and arr[i] == arr[i - 1]:
                continue
            if arr[i] > remaining:
                break  # Prune all larger elements since arr is sorted
            path.append(arr[i])
            _backtrack(i + 1, remaining - arr[i])
            path.pop()

    _backtrack(0, target)
    return results


def can_partition_two_equal_subsets(nums: List[int]) -> bool:
    """Checks if nums can be split into two subsets with equal sum."""
    total = sum(nums)
    if total % 2 != 0:
        return False
    target = total // 2
    arr = sorted(nums, reverse=True)

    def _dfs(idx: int, remaining: int) -> bool:
        if remaining == 0:
            return True
        if idx == len(arr) or remaining < 0:
            return False
        if _dfs(idx + 1, remaining - arr[idx]):
            return True
        return _dfs(idx + 1, remaining)

    return _dfs(0, target)


def main() -> None:
    print("=" * 60)
    print("1. All Unique Subsets Summing to Target")
    print("=" * 60)

    nums = [10, 1, 2, 7, 6, 1, 5]
    target = 8
    matches = find_subsets_with_sum(nums, target)
    print(f"Numbers: {nums}, Target: {target}")
    print(f"Matching Unique Subsets ({len(matches)}):")
    for s in matches:
        print(f"  {s}")

    print("\n" + "=" * 60)
    print("2. Partition Equal Subset Sum (Backtracking Check)")
    print("=" * 60)

    for arr in [[1, 5, 11, 5], [1, 2, 3, 5]]:
        print(f"  {arr} -> Can partition equally? {can_partition_two_equal_subsets(arr)}")


if __name__ == "__main__":
    main()
