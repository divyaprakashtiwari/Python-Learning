# Topic 01: Recursion Problems

Recursion solves a problem by reducing it to smaller, self-similar subproblems until hitting a **base case** that can be answered directly. **Backtracking** extends recursion with a disciplined **choose -> explore -> un-choose** loop to exhaustively search valid configurations while pruning invalid branches early.

---

## 1. Introduction to Recursion & Backtracking

Every sound recursive function requires two essential parts:
1. **Base Case(s):** Terminating condition(s) that stop further recursive calls.
2. **Recursive Step:** Calls the function on a strictly smaller input guaranteed to move toward the base case.

When exploring decision trees (like generating parentheses or finding words in a grid), **backtracking** modifies a shared state (path list, grid cell, visited set), recurses, and then **undoes** that change upon return so sibling branches start cleanly.

---

## 2. Why Use Recursion & Real-World Applications

1. **Divide and Conquer:** Binary exponentiation, Merge Sort, Quick Sort, Tower of Hanoi.
2. **Tree & Graph Structures:** Traversals, AST parsing, filesystem walking, JSON flattening.
3. **Constraint Satisfaction & Search:** Regex engines, puzzle solvers, query planners, compilers.
4. **Combinatorial Enumeration:** Subsets, permutations, combinations, valid syntax generation.

---

## 3. Syntax and Core Templates

### Classic Divide-and-Conquer Template
```python
def solve(problem):
    if is_base_case(problem):
        return base_answer(problem)
    sub_result = solve(smaller(problem))
    return combine(sub_result)
```

### Backtracking Template (Choose / Explore / Un-choose)
```python
def backtrack(state, choices):
    if is_complete(state):
        results.append(copy_of(state))
        return
    for choice in choices:
        if not is_valid(choice, state):
            continue  # Pruning
        apply(choice, state)
        backtrack(state, next_choices)
        undo(choice, state)  # Backtrack
```

---

## 4. Call Stack Mechanics & Complexity

Every recursive call pushes a **stack frame** holding local variables, parameters, and the return address onto the call stack.
- **Space Complexity:** Proportional to the **maximum depth** of the recursion tree (not the total number of calls!).
- **Time Complexity:** Roughly `(number of nodes in recursion tree) * (work per node)`.
- **Python Limit:** Default `sys.getrecursionlimit()` is `1000`. Note that Python does **not** perform Tail Call Optimization (TCO).

---

## 5. Practical Examples

### Example 1: Classic Recursion (Fast Power, GCD, Tower of Hanoi)
- File: `example_01_classic_recursion_power_gcd_tower_of_hanoi.py`
- Implements $O(\log n)$ binary exponentiation (`Pow(x, n)`), Euclidean GCD, and Tower of Hanoi move generation.

### Example 2: String & Structural Recursion (Palindrome, Flatten, Josephus)
- File: `example_02_string_recursion_palindrome_and_flatten.py`
- Checks palindromes using index pointers (no $O(n)$ slicing overhead).
- Flattens arbitrarily nested Python lists.
- Solves the Josephus circle elimination problem in $O(n)$.

### Example 3: Backtracking Classics (Generate Parentheses & Word Search)
- File: `example_03_generate_parentheses_and_word_search.py`
- Implements **Generate Parentheses (LeetCode 22)** with early pruning (`close_used < open_used`).
- Implements **Word Search (LeetCode 79)** with temporary in-place grid marking and restoration.

---

## 6. Output & Verification Walkthrough

```text
============================================================
1. Fast Exponentiation (Binary Exponentiation)
============================================================
  2.0 ^ 10  = 1024.0
  2.0 ^ -3  = 0.125
  3.0 ^ 5   = 243.0

============================================================
3. Tower of Hanoi (n = 3)
============================================================
Total moves: 7 (expected 2^3 - 1 = 7)

============================================================
1. Generate Parentheses (LeetCode 22)
============================================================
n = 3 -> 5 valid combinations:
  ['((()))', '(()())', '(())()', '()(())', '()()()']

============================================================
2. Word Search on 2D Board (LeetCode 79)
============================================================
  Word 'ABCCED' found? : True
  Word 'SEE' found? : True
  Word 'ABCB' found? : False
```

---

## 7. In-Depth Code Explanation

### Avoiding Hidden $O(n^2)$ Cost in String Recursion
Writing `is_palindrome(s[1:-1])` looks concise, but each slice copies $O(n)$ characters in Python, turning an $O(n)$ algorithm into $O(n^2)$ time and space. Passing `(left, right)` integer indices keeps both time and space strictly $O(n)$ (and $O(1)$ extra heap space per frame).

### Pruning via Invariants in Generate Parentheses
Instead of generating all $2^{2n}$ strings and filtering valid ones, enforcing two rules during recursion guarantees **every** leaf is valid:
1. Only add `"("` if `open_used < n`.
2. Only add `")"` if `close_used < open_used`.
This cuts the search space dramatically to the $n$-th Catalan number $C_n = \frac{1}{n+1}\binom{2n}{n}$.

---

## 8. Common Pitfalls & Mistakes

1. **Missing or Unreachable Base Case:**
   - Results in infinite recursion and `RecursionError: maximum recursion depth exceeded`.
2. **Forgetting to Undo State During Backtracking:**
   - Failing to restore `board[r][c] = temp` or call `current.pop()` corrupts sibling search branches.
3. **Appending Mutable Reference Directly to Results:**
   - Writing `results.append(current)` stores references to the *same* list, which ends up empty after backtracking finishes. Always append `current[:]` or `"".join(current)`.
4. **Calling `fast_power(x, n // 2) * fast_power(x, n // 2)` Twice:**
   - Computing the recursive call twice turns $O(\log n)$ into $O(n)$! Save it into `half` once and multiply `half * half`.
5. **Passing Negative Exponents Without Handling Them:**
   - Always check `if exp < 0: return 1.0 / fast_power(base, -exp)` (note: Python arbitrary-precision ints avoid 32-bit overflow on `-exp`).

---

## 9. 5 Practice Questions

1. **Pow(x, n) (LeetCode 50):** Compute $x^n$ for positive, zero, and negative exponents in $O(\log |n|)$.
2. **Generate Parentheses (LeetCode 22):** Produce all valid balanced parenthesis strings of length $2n$.
3. **Word Search (LeetCode 79):** Backtrack across a 2D grid to locate a target word without reusing cells.
4. **Letter Combinations of a Phone Number (LeetCode 17):** Map digit strings to all possible letter sequences.
5. **Find the Winner of the Circular Game (LeetCode 1823):** Solve the Josephus problem recursively and iteratively.

---

## 10. 5 Real-World Interview Questions

1. **Q: What is the difference between pure recursion and backtracking?**
   - **A:** Pure recursion combines results from smaller subproblems to compute a value. Backtracking explores candidate solutions incrementally across a decision tree, abandoning (pruning) partial candidates as soon as they violate constraints and undoing choices to try alternatives.

2. **Q: Does Python support Tail Call Optimization (TCO)?**
   - **A:** No. Guido van Rossum intentionally omitted TCO to preserve full, informative tracebacks during debugging. Deep tail-recursive functions in Python will still hit `RecursionError` and should be converted to `while` loops for large inputs.

3. **Q: What is the space complexity of a recursive algorithm?**
   - **A:** Equal to the maximum depth of the call stack (plus any auxiliary structures created across active frames). For example, Merge Sort has $O(\log n)$ stack frames, while Tower of Hanoi makes $2^n - 1$ total calls but uses only $O(n)$ stack space.

4. **Q: Why must we store `half = fast_power(base, exp // 2)` instead of calling it twice?**
   - **A:** Calling it twice creates a binary recursion tree of depth $\log n$, which has $2^{\log n} = n$ nodes ($O(n)$ time). Caching it in `half` yields a linear recursion chain of $O(\log n)$ calls.

5. **Q: How do you analyze the time complexity of `Generate Parentheses`?**
   - **A:** Only valid balanced sequences are built, counted by the $n$-th Catalan number $C_n \approx \frac{4^n}{n^{3/2}\sqrt{\pi}}$. Joining each string of length $2n$ takes $O(n)$ work, giving overall time $O\left(\frac{4^n}{\sqrt{n}}\right)$.
