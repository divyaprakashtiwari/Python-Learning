# Topic 02: Subsets (Power Set)

Generating **subsets** (the power set) is one of the foundational backtracking patterns. For a set of $n$ distinct elements, there are exactly $2^n$ subsets because each element independently has **two choices**: include or exclude.

---

## 1. Introduction to Subsets

A subset preserves no ordering requirement (unlike permutations) and may have any length from `0` (empty set `[]`) up to `n` (the full input).
- **Distinct elements (`n`):** $2^n$ total subsets.
- **Duplicate elements:** Must sort first and prune sibling duplicates to generate only unique subsets.

---

## 2. Why Use Subset Generation & Real-World Applications

1. **Feature Selection & Ablation Studies:** Testing subsets of ML model features or configuration flags.
2. **Subset Sum / Knapsack Problems:** Choosing items that meet a budget or target capacity.
3. **Access Control & Bitmask Permissions:** Representing combinations of boolean flags in compact integers.
4. **Test-Case Enumeration:** Generating combinations of optional CLI flags or settings.

---

## 3. Syntax and Core Templates

### Pick / Skip Backtracking
```python
def subsets(nums: list[int]) -> list[list[int]]:
    res, path = [], []
    def dfs(start: int) -> None:
        res.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            dfs(i + 1)
            path.pop()
    dfs(0)
    return res
```

### Deduplication Rule for Duplicates (Subsets II)
```python
nums.sort()
for i in range(start, len(nums)):
    if i > start and nums[i] == nums[i - 1]:
        continue  # Skip duplicate at same recursion level
    path.append(nums[i])
    dfs(i + 1)
    path.pop()
```

---

## 4. Comparing the Three Approaches

| Approach | Time Complexity | Aux Space | Notes |
| :--- | :--- | :--- | :--- |
| **Backtracking (DFS)** | $O(n \cdot 2^n)$ | $O(n)$ | Easiest to extend with pruning & duplicate skipping |
| **Iterative Cascading** | $O(n \cdot 2^n)$ | $O(n \cdot 2^n)$ | No recursion stack; simple 3-line loop |
| **Bitmask Enumeration** | $O(n \cdot 2^n)$ | $O(1)$ | Great when $n \le 20$ and you need integer masks |

---

## 5. Practical Examples

### Example 1: Backtracking, Iterative, and Bitmask Subsets (LC 78)
- File: `example_01_subsets_backtrack_iterative_bitmask.py`
- Implements all three standard techniques for generating the power set of `[1, 2, 3]`.

### Example 2: Subsets II with Duplicate Elements (LC 90)
- File: `example_02_subsets_with_duplicates.py`
- Uses sorting plus the `i > start and nums[i] == nums[i - 1]` rule to emit strictly unique subsets without needing a `set` of tuples.

### Example 3: Subset Sum & Partition Equal Subset Sum
- File: `example_03_subset_sum_and_partition.py`
- Finds all unique subsets summing to a target using sorted branch pruning (`if arr[i] > remaining: break`).
- Demonstrates the equal-sum partition decision check (precursor to DP).

---

## 6. Output & Verification Walkthrough

```text
============================================================
All Subsets (Power Set) of [1, 2, 3] (expected 2^3 = 8)
============================================================
1. Backtracking : [[], [3], [2], [2, 3], [1], [1, 3], [1, 2], [1, 2, 3]]
2. Iterative    : [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
3. Bitmask      : [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]

============================================================
1. All Unique Subsets Summing to Target
============================================================
Numbers: [10, 1, 2, 7, 6, 1, 5], Target: 8
Matching Unique Subsets (4):
  [1, 1, 6]
  [1, 2, 5]
  [1, 7]
  [2, 6]
```

---

## 7. In-Depth Code Explanation

### Why `i > start` (NOT `i > 0`) in Subsets II?
For `[1, 2, 2]`:
- Choosing the **first** `2` at `start = 1`, then recursing with `start = 2` allows picking the **second** `2` to form `[1, 2, 2]`. Here `i == start == 2`, so it is **allowed**.
- Once we backtrack to `start = 1` and advance the loop to `i = 2`, we have `i > start` and `nums[2] == nums[1]`. Skipping it avoids generating a duplicate `[1, 2]` branch.

---

## 8. Common Pitfalls & Mistakes

1. **Forgetting `nums.sort()` Before Duplicate Skipping:**
   - Checking `nums[i] == nums[i - 1]` only catches duplicates if identical values are adjacent.
2. **Writing `if i > 0` Instead of `if i > start`:**
   - Erroneously prevents picking the second occurrence of a duplicate value in deeper recursion levels, missing valid subsets like `[2, 2]`.
3. **Appending `path` Instead of `path[:]`:**
   - Produces a list of empty lists `[[], [], ...]` after backtracking pops all items.
4. **Using `if arr[i] > remaining: break` on Negative Numbers:**
   - Early breaking when exceeding `remaining` is valid **only** when all remaining numbers are non-negative.

---

## 9. 5 Practice Questions

1. **Subsets (LeetCode 78):** Generate all $2^n$ subsets of distinct integers.
2. **Subsets II (LeetCode 90):** Generate all unique subsets when input may contain duplicates.
3. **Combination Sum II (LeetCode 40):** Find all unique subsets summing to target (non-negative numbers with duplicates).
4. **Partition Equal Subset Sum (LeetCode 416):** Determine whether array can be split into two equal-sum subsets (optimize from backtracking to DP).
5. **Sum of All Subset XOR Totals (LeetCode 1863):** Compute sum of XOR values across every subset.

---

## 10. 5 Real-World Interview Questions

1. **Q: Why is the time complexity of generating all subsets $O(n \cdot 2^n)$ instead of $O(2^n)$?**
   - **A:** There are $2^n$ subsets, and copying each subset (average length $n/2$) into the result list takes $O(n)$ work, yielding $O(n \cdot 2^n)$ total time.

2. **Q: Explain the difference between `i > start` and `i > 0` when skipping duplicates.**
   - **A:** `i > 0` forbids using a duplicate element even vertically (deeper in the same subset). `i > start` forbids only horizontal duplicates (choosing the same value twice as the next element at the same tree level), preserving valid subsets containing multiple copies like `[2, 2]`.

3. **Q: When would you prefer bitmask enumeration over recursive backtracking?**
   - **A:** When $n$ is small ($n \le 20$), there are no complex pruning constraints, and you want zero recursion overhead or to pass subset states directly as integer DP keys (Bitmask DP).

4. **Q: How do you adapt subset generation for strings or immutable tuples?**
   - **A:** Either collect characters in a mutable `list[str]` and call `"".join(path)` at each record step (optimal $O(n)$), rather than concatenating strings repeatedly.

5. **Q: Why does sorting enable pruning in Subset Sum?**
   - **A:** With non-negative numbers sorted ascending, as soon as `arr[i] > remaining`, every subsequent element `arr[j]` ($j > i$) is also $> remaining$, letting you `break` out of the entire loop rather than just `continue`.
