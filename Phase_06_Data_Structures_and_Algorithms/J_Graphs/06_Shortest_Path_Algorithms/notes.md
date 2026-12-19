# Topic 06: Shortest Path Algorithms

Shortest path algorithms find the minimum-cost path between vertices in a graph. Choosing the right algorithm depends on three key properties: **edge weights** (unweighted, `{0, 1}`, non-negative, or negative), **query scope** (single-source vs all-pairs), and **graph density**.

---

## 1. Introduction to Shortest Path Algorithms

The core operation across almost all shortest path algorithms is **edge relaxation**:
If `dist[u] + weight(u, v) < dist[v]`, we update `dist[v] = dist[u] + weight(u, v)` and record `parent[v] = u`.

### Algorithm Selection Cheat Sheet

| Algorithm | Edge Weights | Scope | Negative Cycles? | Time Complexity |
| :--- | :--- | :--- | :--- | :--- |
| **BFS** | Unweighted (all 1) | Single-source | N/A | $O(V + E)$ |
| **0-1 BFS (Deque)** | `{0, 1}` only | Single-source | N/A | $O(V + E)$ |
| **Dijkstra (Heap)** | Non-negative ($\ge 0$) | Single-source | Fails | $O((V + E) \log V)$ |
| **Bellman-Ford** | Any (incl. negative) | Single-source | Detects them | $O(V \cdot E)$ |
| **Floyd-Warshall** | Any (incl. negative) | All-pairs | Detects them | $O(V^3)$ |
| **DAG Topo-Relax** | Any (incl. negative) | Single-source | No cycles in DAG | $O(V + E)$ |

*(Dijkstra is covered in full depth in Topic 07.)*

---

## 2. Why Use Multiple Shortest Path Algorithms?

1. **Performance:** Using Bellman-Ford on an unweighted or `{0, 1}` graph wastes orders of magnitude more time than BFS or 0-1 BFS.
2. **Correctness:** Dijkstra breaks silently when negative edges exist; Bellman-Ford and Floyd-Warshall handle negative weights safely.
3. **Real-World Systems:**
   - **0-1 BFS:** Grid navigation with free moves vs paid overrides, minimal state flips.
   - **Bellman-Ford:** Currency arbitrage detection (converting log exchange rates turns profitable loops into negative cycles), RIP routing protocol.
   - **Floyd-Warshall:** Small dense networks, transitive closure, precomputing lookup tables for all pairs of cities/routers.

---

## 3. Syntax and Core Templates

### 0-1 BFS (Deque)
```python
dq = deque([start])
dist[start] = 0
while dq:
    u = dq.popleft()
    for v, w in adj[u]:
        if dist[u] + w < dist[v]:
            dist[v] = dist[u] + w
            dq.appendleft(v) if w == 0 else dq.append(v)
```

### Bellman-Ford (Relax $V-1$ Times)
```python
for _ in range(n - 1):
    for u, v, w in edges:
        if dist[u] + w < dist[v]:
            dist[v] = dist[u] + w
# One more pass detects reachable negative cycles
```

### Floyd-Warshall (All-Pairs DP)
```python
for k in range(n):
    for i in range(n):
        for j in range(n):
            dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
```

---

## 4. Mechanics & Loop Order

- **0-1 BFS Deque Invariant:** At any moment, the deque contains vertices at only two consecutive distance levels: `d` (at the front) and `d + 1` (at the back). Pushing weight-0 neighbors to the front and weight-1 neighbors to the back preserves sorted order in $O(1)$ per push.
- **Bellman-Ford Pass Bound:** Any simple shortest path in a graph of $V$ vertices contains at most $V - 1$ edges. Therefore, after $V - 1$ full relaxation rounds, all shortest distances must converge—unless a negative cycle allows reducing distances forever.
- **Floyd-Warshall `k` Loop Placement:** The intermediate vertex loop `for k in range(n)` **must** be the outermost loop so that step `k` builds strictly upon shortest paths using intermediate vertices in `{0..k-1}`.

---

## 5. Practical Examples

### Example 1: 0-1 BFS using Deque
- File: `example_01_zero_one_bfs_deque.py`
- Implements linear-time shortest path for `{0, 1}` weighted graphs.
- Solves **Minimum Cost to Make at Least One Valid Path (LeetCode 1368)** on a 2D arrow grid.

### Example 2: Bellman-Ford & Negative Cycle Detection
- File: `example_02_bellman_ford_negative_cycles.py`
- Handles negative edge weights with early termination when no updates occur.
- Detects reachable negative weight cycles on the $V$-th pass.
- Reconstructs full shortest paths via predecessor pointers.

### Example 3: Floyd-Warshall All-Pairs Shortest Path
- File: `example_03_floyd_warshall_all_pairs.py`
- Computes the complete all-pairs shortest distance matrix.
- Reconstructs paths between arbitrary `(u, v)` pairs via a `next_node` matrix.
- Detects negative cycles by inspecting diagonal entries (`dist[i][i] < 0`).

---

## 6. Output & Verification Walkthrough

```text
============================================================
1. 0-1 BFS on Weighted Graph (Weights in {0, 1})
============================================================
Shortest distances from node 0:
  0 -> 0: cost 0
  0 -> 1: cost 0
  0 -> 2: cost 1
  0 -> 3: cost 1
  0 -> 4: cost 1

============================================================
1. Bellman-Ford with Negative Edges (No Negative Cycle)
============================================================
Negative cycle detected? : False
  0 -> 0: dist =  0 | path = 0
  0 -> 1: dist =  2 | path = 0 -> 2 -> 3 -> 1
  0 -> 2: dist =  7 | path = 0 -> 2
  0 -> 3: dist =  4 | path = 0 -> 2 -> 3
  0 -> 4: dist = -2 | path = 0 -> 2 -> 3 -> 1 -> 4
```

---

## 7. In-Depth Code Explanation

### Handling `INF` Carefully in Bellman-Ford & Floyd-Warshall
Always guard relaxations with `if dist[u] != float("inf"):` (or `if dist[i][k] == INF: continue`). Otherwise, in graphs with negative edges, `inf + (-5)` stays `inf`, and unreachable negative cycles might accidentally appear reachable or corrupt comparisons when using large sentinel integers (like `10**9`).

### Parallel Edges in Floyd-Warshall
When initializing the matrix from an edge list, use `if w < dist[u][v]: dist[u][v] = w` instead of blind assignment so a heavier parallel edge never overwrites a lighter one.

---

## 8. Common Pitfalls & Mistakes

1. **Using BFS or Dijkstra with Negative Weights:**
   - Dijkstra locks in a vertex's distance once popped; a later negative edge can create a shorter path that Dijkstra misses.
2. **Putting `k` as the Innermost Loop in Floyd-Warshall:**
   - Writing `for i: for j: for k:` is incorrect and produces suboptimal distances on multi-hop paths.
3. **Appending Weight-0 Nodes to the Back in 0-1 BFS:**
   - Weight-0 edges must use `dq.appendleft(v)` to maintain non-decreasing distance order.
4. **Forgetting the Early-Exit Check or Negative-Cycle Pass in Bellman-Ford:**
   - Checking `if not updated: break` speeds up practical runs significantly; omitting the $V$-th pass hides negative cycles.
5. **Running Floyd-Warshall on Large Graphs:**
   - Because time is $O(V^3)$, Floyd-Warshall is generally practical only for $V \le 500$.

---

## 9. 5 Practice Questions

1. **Minimum Cost to Make at Least One Valid Path (LeetCode 1368):** Classic 0-1 BFS grid problem.
2. **Minimum Obstacle Removal to Reach Corner (LeetCode 2290):** Find path from top-left to bottom-right removing fewest obstacle cells (`0` = empty, `1` = obstacle) via 0-1 BFS.
3. **Cheapest Flights Within K Stops (LeetCode 787):** Bellman-Ford limited to `K + 1` relaxation iterations (copy `dist` each round).
4. **Find the City With the Smallest Number of Neighbors at a Threshold Distance (LeetCode 1334):** Direct Floyd-Warshall application.
5. **Currency Arbitrage Detection:** Given exchange rates `r(i, j)`, detect a cycle whose product exceeds 1 by applying Bellman-Ford to weights `-log(r(i, j))`.

---

## 10. 5 Real-World Interview Questions

1. **Q: Why does 0-1 BFS run in $O(V + E)$ while Dijkstra takes $O((V + E) \log V)$?**
   - **A:** Because edge weights are only `0` or `1`, a deque maintains vertices in sorted distance order (`d` at front, `d + 1` at back) with $O(1)$ operations, avoiding the $O(\log V)$ priority queue overhead.

2. **Q: How does Bellman-Ford detect a negative weight cycle?**
   - **A:** All shortest simple paths have at most $V - 1$ edges. After relaxing all edges $V - 1$ times, perform one more pass over all edges. If any edge can still reduce a distance, a negative cycle reachable from the source must exist.

3. **Q: Why must `k` be the outermost loop in Floyd-Warshall?**
   - **A:** Because Floyd-Warshall is a DP over the set of allowed intermediate vertices `{0..k}`. Making `k` outermost ensures that when relaxing `(i, j)` through `k`, both `dist[i][k]` and `dist[k][j]` already hold optimal distances using only vertices `< k`.

4. **Q: How do you find all-pairs shortest paths in a sparse graph with negative weights (no negative cycles)?**
   - **A:** **Johnson's algorithm** reweights edges via one Bellman-Ford run from a dummy vertex to make all weights non-negative, then runs Dijkstra from every vertex, achieving $O(V E + V^2 \log V)$, which beats Floyd-Warshall's $O(V^3)$ on sparse graphs.

5. **Q: How do you limit Bellman-Ford to at most $K$ edges (stops)?**
   - **A:** Run the relaxation loop `K + 1` times and read from the **previous** iteration's distance array (`prev = dist[:]`) while writing into `dist` so paths cannot sneak in extra edges during the same round.
