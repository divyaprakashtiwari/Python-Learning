# Topic 07: Dijkstra's Algorithm

Dijkstra's Algorithm is the gold-standard greedy algorithm for finding **single-source shortest paths** in weighted graphs with **non-negative edge weights**.

---

## 1. Introduction to Dijkstra's Algorithm

Starting from a `source` vertex at distance `0`, Dijkstra repeatedly picks the unvisited vertex `u` with the **smallest known distance** using a min-heap (priority queue), finalizes its distance, and relaxes all outgoing edges `(u, v, w)`.

### Core Properties
- **Weight Constraint:** All edge weights must be non-negative ($w \ge 0$).
- **Paradigm:** Greedy (each popped vertex with minimum distance is permanently optimal).
- **Time Complexity:** $O((V + E) \log V)$ with a binary min-heap (`heapq`).
- **Space Complexity:** $O(V + E)$ for adjacency list, distance array, and heap.

---

## 2. Why Use Dijkstra & Real-World Applications

1. **GPS Navigation & Mapping:** Finding fastest routes on road networks with positive travel times.
2. **Network Routing (OSPF / IS-IS):** Computing minimum-latency packet forwarding paths across IP routers.
3. **Robotics & Game AI:** Base algorithm behind A* search (A* is Dijkstra plus an admissible heuristic).
4. **Telecom & Flight Planning:** Minimizing latency, hop cost, or constrained fare budgets.

---

## 3. Syntax and Core Template (Lazy Deletion)

Python's `heapq` does not support an $O(\log V)$ `decrease_key` operation. Instead, we push updated `(new_dist, v)` pairs and discard stale entries upon popping:

```python
import heapq

def dijkstra(n: int, adj: dict, src: int) -> list[float]:
    dist = [float("inf")] * n
    dist[src] = 0
    heap = [(0, src)]

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue  # Skip stale heap entry
        for v, w in adj[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(heap, (d + w, v))
    return dist
```

---

## 4. Why Greedy Settlement Works (and Fails on Negative Edges)

When `u` is popped from the min-heap with distance `d`, every other vertex still in the heap has distance $\ge d$. Because all remaining edges have weight $\ge 0$, any path detouring through another queued vertex can only have total cost $\ge d$. Therefore, `dist[u]` can never be improved later.

If a **negative edge** exists, a vertex with higher initial distance could later take that negative edge and beat `d`, breaking Dijkstra's core invariant.

---

## 5. Practical Examples

### Example 1: Standard Min-Heap Dijkstra with Path Reconstruction
- File: `example_01_dijkstra_min_heap_implementation.py`
- Implements lazy deletion, predecessor tracking, and path reconstruction.
- Demonstrates early exit optimization for single-pair `(source, target)` queries.

### Example 2: Network Delay Time & Cheapest Flights Within K Stops
- File: `example_02_network_delay_time_and_cheapest_flights.py`
- Solves **Network Delay Time (LeetCode 743)**.
- Solves **Cheapest Flights Within K Stops (LeetCode 787)** using a state-space heap `(cost, city, stops)` pruned by `best_stops[u]`.

### Example 3: Dijkstra on a 2D Grid (Minimum Effort Path)
- File: `example_03_dijkstra_grid_path_with_minimum_effort.py`
- Solves **Path With Minimum Effort (LeetCode 1631)** where path cost is the maximum step height difference.
- Also demonstrates standard 4-directional minimum-sum weighted grid traversal.

---

## 6. Output & Verification Walkthrough

```text
============================================================
1. Dijkstra's Algorithm (Single-Source Shortest Paths)
============================================================
Shortest paths from node 0:
  0 -> 0: dist =  0 | path = 0
  0 -> 1: dist =  3 | path = 0 -> 2 -> 1
  0 -> 2: dist =  1 | path = 0 -> 2
  0 -> 3: dist =  4 | path = 0 -> 2 -> 1 -> 3
  0 -> 4: dist =  7 | path = 0 -> 2 -> 1 -> 3 -> 4
  0 -> 5: dist =  9 | path = 0 -> 2 -> 1 -> 3 -> 4 -> 5

============================================================
2. Cheapest Flights Within K Stops (LeetCode 787)
============================================================
Cheapest 0 -> 3 with at most 1 stop: 700
Cheapest 0 -> 3 with at most 0 stop: -1

============================================================
1. Path With Minimum Effort (LeetCode 1631)
============================================================
Minimum Effort Path Cost: 2
```

---

## 7. In-Depth Code Explanation

### State-Space Dijkstra (LeetCode 787)
In Cheapest Flights Within K Stops, a cheaper path to city `u` might use **too many stops**, making it impossible to reach `dst` within `k` stops. Conversely, a slightly more expensive path using **fewer stops** might succeed.
Therefore, we cannot prune strictly on `dist[u]`. Instead, because the heap pops states in increasing order of `cost`, we track `best_stops[u]` (the fewest stops seen so far at vertex `u`). If a later, costlier entry arrives with `stops >= best_stops[u]`, it is strictly dominated in both cost and stops and can be safely skipped.

---

## 8. Common Pitfalls & Mistakes

1. **Omitting `if d > dist[u]: continue`:**
   - Without lazy-deletion filtering, the algorithm re-relaxes all outgoing edges for stale heap entries, degrading performance severely on dense graphs.
2. **Using Dijkstra with Negative Edge Weights:**
   - Even without a negative cycle, a single negative edge can cause wrong answers. Switch to **Bellman-Ford**.
3. **Putting Node Before Distance in the Heap Tuple:**
   - Python sorts tuples lexicographically. Pushing `(node, dist)` sorts by node ID instead of distance! Always push `(dist, node)`.
4. **Marking Nodes Visited at Push Time Instead of Pop Time:**
   - Unlike unweighted BFS, the first time a neighbor is *pushed* is not guaranteed to be its shortest path. Always finalize/prune when **popped**.
5. **Forgetting Stop/Constraint Pruning in State-Space Dijkstra:**
   - Without `best_stops[u]` (or `(node, stops)` state), cyclic graphs can re-push states unnecessarily until `stops > k`.

---

## 9. 5 Practice Questions

1. **Network Delay Time (LeetCode 743):** Return the minimum time for all nodes to receive a broadcast signal.
2. **Path with Maximum Probability (LeetCode 1514):** Use a max-heap (negated probabilities) where path score is the product of probabilities in `[0, 1]`.
3. **Path With Minimum Effort (LeetCode 1631):** Minimax grid path minimizing the largest adjacent height jump.
4. **Swim in Rising Water (LeetCode 778):** Find the earliest time to swim from `(0, 0)` to `(n-1, n-1)` using minimax Dijkstra.
5. **Second Minimum Time to Reach Destination (LeetCode 2045):** Track both shortest and strictly second-shortest distances per vertex.

---

## 10. 5 Real-World Interview Questions

1. **Q: Why does Dijkstra's algorithm fail on negative edge weights?**
   - **A:** Dijkstra greedily assumes once a vertex is popped with minimum distance `d`, no future path can lower it. A negative edge from a later, higher-distance vertex can reduce the total cost below `d`, invalidating the assumption.

2. **Q: How do you handle Python's lack of `decrease_key` in `heapq`?**
   - **A:** Use **lazy deletion**: push the new `(new_dist, v)` pair onto the heap without removing the old one. When popping `(d, u)`, if `d > dist[u]`, simply ignore it and `continue`. This keeps time complexity at $O((V + E) \log V)$ because heap size is at most $E$ and $\log E = O(\log V)$.

3. **Q: How can Dijkstra be generalized for "maximum probability" or "minimum bottleneck" paths?**
   - **A:** Replace addition with multiplication (using a max-heap for probabilities in `[0, 1]`) or `max(curr_effort, edge_weight)` for minimax bottleneck paths. Both preserve the monotonicity property required by Dijkstra's greedy settlement.

4. **Q: What is the difference between Dijkstra and A* search?**
   - **A:** Dijkstra expands vertices ordered solely by `g(n)` (exact cost from source). A* orders vertices by `f(n) = g(n) + h(n)`, where `h(n)` is an admissible heuristic estimating remaining cost to the goal, drastically reducing explored nodes in spatial pathfinding.

5. **Q: When is an early exit inside Dijkstra guaranteed to be optimal?**
   - **A:** The instant the target vertex `t` is **popped** from the min-heap (not when it is first pushed/relaxed), its distance `dist[t]` is guaranteed to be globally optimal and you may safely `break`.
