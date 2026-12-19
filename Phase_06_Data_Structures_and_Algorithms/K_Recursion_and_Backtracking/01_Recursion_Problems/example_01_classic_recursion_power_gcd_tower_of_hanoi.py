"""
Example 01: Classic Recursion Problems - Fast Power, Euclidean GCD, Tower of Hanoi

Demonstrates:
1. Binary Exponentiation (Pow(x, n)) in O(log n) recursive calls.
2. Euclidean Algorithm for Greatest Common Divisor (GCD).
3. Tower of Hanoi demonstrating divide-and-conquer move generation (2^n - 1 moves).

Time Complexity:
- Fast Power: O(log n)
- GCD: O(log(min(a, b)))
- Tower of Hanoi: O(2^n)
Space Complexity: O(log n) for power/gcd, O(n) call stack for Hanoi.
"""

from typing import List, Tuple


def fast_power(base: float, exp: int) -> float:
    """Computes base ** exp using divide-and-conquer recursion (LeetCode 50)."""
    if exp == 0:
        return 1.0
    if exp < 0:
        return 1.0 / fast_power(base, -exp)

    half = fast_power(base, exp // 2)
    if exp % 2 == 0:
        return half * half
    return half * half * base


def gcd(a: int, b: int) -> int:
    """Computes greatest common divisor using Euclidean recursion."""
    if b == 0:
        return abs(a)
    return gcd(b, a % b)


def tower_of_hanoi(
    n: int, source: str, target: str, auxiliary: str, moves: List[Tuple[int, str, str]]
) -> None:
    """Records all moves required to transfer n disks from source to target."""
    if n == 0:
        return
    # Step 1: Move top n-1 disks out of the way to auxiliary peg
    tower_of_hanoi(n - 1, source, auxiliary, target, moves)
    # Step 2: Move largest disk directly to target peg
    moves.append((n, source, target))
    # Step 3: Move n-1 disks from auxiliary onto target peg
    tower_of_hanoi(n - 1, auxiliary, target, source, moves)


def main() -> None:
    print("=" * 60)
    print("1. Fast Exponentiation (Binary Exponentiation)")
    print("=" * 60)
    print(f"  2.0 ^ 10  = {fast_power(2.0, 10)}")
    print(f"  2.0 ^ -3  = {fast_power(2.0, -3)}")
    print(f"  3.0 ^ 5   = {fast_power(3.0, 5)}")

    print("\n" + "=" * 60)
    print("2. Euclidean GCD")
    print("=" * 60)
    for a, b in [(48, 18), (105, 45), (17, 13)]:
        print(f"  gcd({a}, {b}) = {gcd(a, b)}")

    print("\n" + "=" * 60)
    print("3. Tower of Hanoi (n = 3)")
    print("=" * 60)
    moves: List[Tuple[int, str, str]] = []
    tower_of_hanoi(3, "A", "C", "B", moves)
    print(f"Total moves: {len(moves)} (expected 2^3 - 1 = 7)")
    for step, (disk, src, dst) in enumerate(moves, start=1):
        print(f"  Step {step}: Move disk {disk} from {src} -> {dst}")


if __name__ == "__main__":
    main()
