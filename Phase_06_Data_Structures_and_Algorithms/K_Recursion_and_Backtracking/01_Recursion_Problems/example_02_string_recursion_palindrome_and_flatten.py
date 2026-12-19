"""
Example 02: Structural & String Recursion - Palindrome, Reverse, Flatten, Josephus

Demonstrates:
1. Checking palindromes recursively using two indices (O(1) slice avoidance).
2. Recursively flattening arbitrarily nested lists.
3. Solving the Josephus problem in O(n) via mathematical recurrence.

Time Complexity:
- Palindrome: O(n)
- Flatten: O(total elements)
- Josephus: O(n)
Space Complexity: O(n) recursion depth (or O(depth) for flatten).
"""

from typing import Any, List


def is_palindrome(text: str, left: int = 0, right: int = -1) -> bool:
    """Checks if text is a palindrome using index pointers (avoids string slicing)."""
    if right == -1:
        right = len(text) - 1
    if left >= right:
        return True
    if text[left] != text[right]:
        return False
    return is_palindrome(text, left + 1, right - 1)


def flatten_nested_list(data: List[Any]) -> List[Any]:
    """Flattens arbitrarily nested lists into a single flat list."""
    result: List[Any] = []
    for item in data:
        if isinstance(item, list):
            result.extend(flatten_nested_list(item))
        else:
            result.append(item)
    return result


def josephus(n: int, k: int) -> int:
    """Returns 0-indexed survivor position when every k-th person is eliminated."""
    if n == 1:
        return 0
    return (josephus(n - 1, k) + k) % n


def main() -> None:
    print("=" * 60)
    print("1. Recursive Palindrome Check (Index Pointers)")
    print("=" * 60)
    for word in ["racecar", "level", "python", "madam", ""]:
        print(f"  '{word}' -> {is_palindrome(word)}")

    print("\n" + "=" * 60)
    print("2. Flatten Arbitrarily Nested List")
    print("=" * 60)
    nested = [1, [2, [3, 4], 5], [[6]], [], 7]
    print("  Nested :", nested)
    print("  Flat   :", flatten_nested_list(nested))

    print("\n" + "=" * 60)
    print("3. Josephus Problem (Survivor Position)")
    print("=" * 60)
    for n, k in [(5, 2), (7, 3), (6, 4)]:
        winner_1_based = josephus(n, k) + 1
        print(f"  n={n}, k={k} -> 1-indexed survivor: Person {winner_1_based}")


if __name__ == "__main__":
    main()
