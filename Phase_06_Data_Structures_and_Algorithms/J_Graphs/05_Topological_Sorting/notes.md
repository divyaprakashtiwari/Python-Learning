# Topic 05: Topological Sorting

Topological Sorting produces a linear ordering of vertices in a **Directed Acyclic Graph (DAG)** such that for every directed edge `u -> v`, vertex `u` appears **before** vertex `v` in the ordering.

---

## 1. Introduction to Topological Sorting

A topological order exists **if and only if** the directed graph is a **DAG** (contains no directed cycles). A single DAG can have multiple valid topological orderings whenever two or more vertices have no dependency path between them.

### Core Properties
- **Graph Requirement:** Directed Acyclic Graph (DAG) only.
- **Uniqueness:** Not necessarily unique (unique iff the DAG contains a Hamiltonian path).
- **Time Complexity:** $O(V + E)$ for both Kahn's BFS and DFS post-order.
- **Space Complexity:** $O(V + E)$ for adjacency list, indegree/state array, and queue/stack.

---

## 2. Why Use Topological Sorting & Real-World Applications

1. **Course Scheduling:** Ordering university courses based on prerequisite requirements.
2. **Build Systems (Make, Bazel, Gradle):** Compiling source modules before linking libraries that depend on them.
3. **Package Managers (pip, npm, apt):** Installing transitive dependencies in a conflict-free sequence.
4. **CI/CD Pipelines & Task Orchestration (Airflow):** Executing workflow stages only after upstream tasks succeed.
5. **Spreadsheet Evaluation:** Recalculating formula cells after all referenced cells are updated.

---

## 3. Syntax and Core Algorithms

### Kahn's Algorithm (Indegree BFS)
```python
def kahn_topo(n: int, adj: list[list[int]], indegree: list[int]) -> list[int]:
    queue = deque(i for i in range(n) if indegree[i] == 0)
    order = []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in adj[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    return order if len(order) == n else []
```

### DFS Post-Order (Reverse Finish Time)
```python
def dfs_topo(u: int, adj: list[list[int]], state: list[int], out: list[int]) -> bool:
    state[u] = 1  # visiting
    for v in adj[u]:
        if state[v] == 1:
            return False  # cycle
        if state[v] == 0 and not dfs_topo(v, adj, state, out):
            return False
    state[u] = 2  # visited
    out.append(u)
    return True
```

---

## 4. Mechanics: Kahn's BFS vs DFS Post-Order

| Aspect | Kahn's Algorithm (BFS) | DFS Post-Order |
| :--- | :--- | :--- |
| **Core Idea** | Repeatedly peel nodes with `indegree == 0` | Append node after all descendants finish; reverse |
| **Data Structure** | `deque` (or `heapq` for lexicographical order) | Call stack (or explicit stack) |
| **Cycle Detection** | `len(order) < V` | Encountering a `VISITING` (Gray) node |
| **Lexicographical Min** | Easy: swap `deque` for min-heap ($O((V+E)\log V)$) | Hard / not directly supported |
| **Stack Overflow Risk** | None (iterative) | Yes in Python if recursive on deep DAGs |

---

## 5. Practical Examples

### Example 1: Kahn's Algorithm (Indegree BFS & Min-Heap)
- File: `example_01_kahns_algorithm_indegree_bfs.py`
- Computes a valid topological ordering with a FIFO queue.
- Computes the lexicographically smallest topological ordering using `heapq`.
- Demonstrates automatic cycle detection when `len(order) != V`.

### Example 2: DFS Post-Order Topological Sort
- File: `example_02_dfs_postorder_topological_sort.py`
- Implements both recursive 3-color DFS and iterative stack-based post-order DFS.
- Includes a helper `is_valid_order()` verifying `pos[u] < pos[v]` for all edges.
- Tests both DAG and cyclic graph inputs.

### Example 3: Course Schedule I & II and Build Pipelines
- File: `example_03_course_schedule_i_and_ii.py`
- Solves **Course Schedule I (LeetCode 207)** and **Course Schedule II (LeetCode 210)**.
- Demonstrates string-labeled task dependency resolution for CI/CD pipelines.

---

## 6. Output & Verification Walkthrough

```text
============================================================
1. Standard Kahn's Algorithm (Indegree BFS)
============================================================
Directed Edges           : [(5, 2), (5, 0), (4, 0), (4, 1), (2, 3), (3, 1)]
Initial Indegrees        : [2, 2, 1, 1, 0, 0]
Kahn's BFS Order         : [4, 5, 2, 0, 3, 1]
Lexicographical Min Order: [4, 5, 0, 2, 3, 1]

============================================================
1. Course Schedule I & II (Valid DAG)
============================================================
Courses: 4, Prerequisites: [[1, 0], [2, 0], [3, 1], [3, 2]]
Can finish all courses? : True
Valid course order      : [0, 1, 2, 3]

============================================================
3. Software Build Pipeline Dependency Resolution
============================================================
Build Order: lint -> compile -> test -> package -> deploy
```

---

## 7. In-Depth Code Explanation

### Why Reverse Post-Order Works in DFS
In a DAG, when DFS starts at node `u`, it recursively explores every node `v` reachable from `u` before finishing `u`. Therefore, every descendant `v` is appended to `post_order` **strictly before** `u`. Reversing `post_order` places `u` **strictly before** every `v` such that there is an edge `u -> v`.

### Why Edge Direction Matters in Course Schedule
In LeetCode 207/210, each prerequisite pair is `[course, prereq]`, meaning `prereq` must happen **before** `course`. Thus the directed edge is `prereq -> course`, and `indegree[course]` is incremented. Reversing this edge produces the exact opposite order.

---

## 8. Common Pitfalls & Mistakes

1. **Forgetting to Reverse DFS Post-Order:**
   - Raw DFS finish order places dependents before prerequisites. Always call `.reverse()` at the end.
2. **Ignoring Cycles in Input:**
   - Assuming a graph is a DAG without checking `len(order) == V` (Kahn's) or 3-state coloring (DFS) silently returns an incomplete or invalid list.
3. **Mutating Edge Direction `[course, prereq]` Backwards:**
   - Always verify whether `[a, b]` means "`a` depends on `b`" (`b -> a`) or "`a` precedes `b`" (`a -> b`).
4. **Assuming Topological Order is Unique:**
   - Comparing against a single hardcoded output can fail unit tests; validate the invariant `pos[u] < pos[v]` for every edge `(u, v)`.
5. **Recursive DFS Depth Limit:**
   - A chain of 5,000 tasks overflows Python's default recursion limit of 1,000. Prefer Kahn's BFS or iterative DFS for production workloads.

---

## 9. 5 Practice Questions

1. **Course Schedule II (LeetCode 210):** Return any valid course ordering, or an empty array if a cycle prevents completion.
2. **Alien Dictionary (LeetCode 269):** Infer character ordering from a sorted list of words in an unknown language using topological sort.
3. **Minimum Height Trees / Parallel Courses (LeetCode 1136):** Find the minimum number of semesters needed to complete all courses using level-by-level Kahn's BFS.
4. **Sequence Reconstruction (LeetCode 444):** Verify whether a given sequence is the *unique* topological ordering determined by a list of subsequences.
5. **Longest Path in a DAG:** Compute the longest path in a weighted DAG in $O(V + E)$ by relaxing edges in topological order.

---

## 10. 5 Real-World Interview Questions

1. **Q: When does a directed graph have a valid topological sort?**
   - **A:** If and only if it is a Directed Acyclic Graph (DAG). If any directed cycle exists, at least two vertices mutually depend on each other, so no linear ordering can place both before the other.

2. **Q: How do you find the lexicographically smallest topological ordering?**
   - **A:** Use Kahn's algorithm, replacing the FIFO `deque` with a min-heap (`heapq`). At every step, pop the smallest vertex whose indegree is 0. Time complexity becomes $O((V + E) \log V)$.

3. **Q: How can you tell if a DAG has a unique topological ordering?**
   - **A:** During Kahn's algorithm, check that the queue never contains more than **1** vertex at any point. Equivalently, there must be a directed edge between every pair of consecutive vertices in the resulting order (a Hamiltonian path).

4. **Q: Why is topological sort used in Dynamic Programming on DAGs?**
   - **A:** Processing nodes in topological order guarantees that all prerequisite subproblems (incoming edges) are completely solved before computing the DP value of the current node, enabling $O(V + E)$ shortest/longest path algorithms even with negative edge weights.

5. **Q: Why does a simple 2-state `visited` set fail in DFS topological sort?**
   - **A:** It cannot distinguish a harmless diamond (finished node, `VISITED`) from a cycle (active ancestor on the recursion stack, `VISITING`). A 3-state array catches back-edges accurately.
