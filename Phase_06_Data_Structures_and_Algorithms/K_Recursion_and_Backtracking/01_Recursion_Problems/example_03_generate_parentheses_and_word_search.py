"""
Example 03: Backtracking Classics - Generate Parentheses (LC 22) & Word Search (LC 79)

Demonstrates:
1. Generate Parentheses (LeetCode 22): Pruning invalid branches early using
   (open_count, close_count) invariants.
2. Word Search (LeetCode 79): 2D grid backtracking with temporary cell masking
   and state restoration.

Time Complexity:
- Generate Parentheses: O(4^n / sqrt(n)) (Catalan number C_n)
- Word Search: O(R * C * 3^L) where L is word length
Space Complexity: O(n) for parentheses, O(L) recursion depth for Word Search.
"""

from typing import List


def generate_parentheses(n: int) -> List[str]:
    """LeetCode 22: Generates all well-formed parentheses combinations of n pairs."""
    results: List[str] = []
    current: List[str] = []

    def _backtrack(open_used: int, close_used: int) -> None:
        if len(current) == 2 * n:
            results.append("".join(current))
            return

        if open_used < n:
            current.append("(")
            _backtrack(open_used + 1, close_used)
            current.pop()

        if close_used < open_used:
            current.append(")")
            _backtrack(open_used, close_used + 1)
            current.pop()

    _backtrack(0, 0)
    return results


def word_search(board: List[List[str]], word: str) -> bool:
    """LeetCode 79: Checks if word exists in board using adjacent horizontal/vertical cells."""
    rows, cols = len(board), len(board[0])

    def _dfs(r: int, c: int, idx: int) -> bool:
        if idx == len(word):
            return True
        if (
            r < 0
            or r >= rows
            or c < 0
            or c >= cols
            or board[r][c] != word[idx]
        ):
            return False

        # Temporarily mark cell visited so it cannot be reused in the same path
        temp = board[r][c]
        board[r][c] = "#"

        found = (
            _dfs(r + 1, c, idx + 1)
            or _dfs(r - 1, c, idx + 1)
            or _dfs(r, c + 1, idx + 1)
            or _dfs(r, c - 1, idx + 1)
        )

        # Backtrack: restore original character
        board[r][c] = temp
        return found

    for r in range(rows):
        for c in range(cols):
            if board[r][c] == word[0] and _dfs(r, c, 0):
                return True
    return False


def main() -> None:
    print("=" * 60)
    print("1. Generate Parentheses (LeetCode 22)")
    print("=" * 60)
    parens_3 = generate_parentheses(3)
    print(f"n = 3 -> {len(parens_3)} valid combinations:")
    print(" ", parens_3)

    print("\n" + "=" * 60)
    print("2. Word Search on 2D Board (LeetCode 79)")
    print("=" * 60)
    board = [
        ["A", "B", "C", "E"],
        ["S", "F", "C", "S"],
        ["A", "D", "E", "E"],
    ]
    print("Board:")
    for row in board:
        print(" ", row)
    for target in ["ABCCED", "SEE", "ABCB"]:
        print(f"  Word '{target}' found? : {word_search(board, target)}")


if __name__ == "__main__":
    main()
