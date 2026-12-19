# Topic 08: Minimum Spanning Tree (MST)

A **Minimum Spanning Tree (MST)** of a connected, undirected, weighted graph is a subset of edges that connects **all** vertices together, contains **no cycles**, and has the **minimum possible total edge weight**.

---

## 1. Introduction to Minimum Spanning Trees

For a connected graph with $V$ vertices:
- Any spanning tree contains **exactly $V - 1$ edges**.
- If the graph is disconnected, the union of MSTs across components is called a **Minimum Spanning Forest (MSF)**.
- If all edge weights are distinct, the MST is **unique**.

### Two Classic Greedy Algorithms
- **Kruskal's Algorithm:** Edge-centric — sort edges ascending and add each edge that doesn't create a cycle (using Union-Find / DSU).
- **Prim's Algorithm:** Vertex-centric — start from one vertex and repeatedly attach the cheapest edge connecting the visited tree to an unvisited vertex.

---

## 2. Why Use MST & Real-World Applications

1. **Fiber-Optic, Electrical & Pipeline Networks:** Connecting cities or buildings with minimum total cable/pipe length.
2. **Cluster Analysis (Single-Linkage Clustering):** Removing the $K - 1$ heaviest edges from an MST yields $K$ natural clusters.
3. **Network Broadcast Design:** Ensuring all nodes remain reachable with zero redundant loops and minimum maintenance cost.
4. **Approximation Algorithms:** Building a 2-approximation for the Metric Traveling Salesperson Problem (TSP).

---

## 3. Syntax and Core Comparison

### Kruskal's vs Prim's

| Aspect | Kruskal's Algorithm | Prim's (Min-Heap) | Prim's (Array, Dense) |
| :--- | :--- | :--- | :--- |
| **Strategy** | Global edge sorting + DSU | Expand tree via min-heap | Expand tree via linear scan |
| **Time Complexity** | $O(E \log E)$ | $O((V + E) \log V)$ | $O(V^2)$ |
| **Space Complexity** | $O(V + E)$ | $O(V + E)$ | $O(V)$ |
| **Best For** | Sparse graphs / edge lists | Sparse-to-medium graphs | Dense / complete graphs |
| **Disconnected Input** | Produces MSF naturally | Needs outer loop over nodes | Needs outer loop over nodes |

### Kruskal's Core Loop
```python
edges.sort(key=lambda e: e[2])
for u, v, w in edges:
    if dsu.union(u, v):
        total += w
        mst.append((u, v, w))
```

### Prim's Core Loop
```python
heap = [(0, start, None)]
while heap and len(visited) < n:
    w, u, parent = heapq.heappop(heap)
    if u in visited:
        continue
    visited.add(u)
    total += w
    for v, wt in adj[u]:
        if v not in visited:
            heapq.heappush(heap, (wt, v, u))
```

---

## 4. Cut Property & Cycle Property

Both algorithms are proven correct by two foundational theorems:
- **Cut Property (Prim's & Kruskal's):** For any partition (cut) of the vertices into two non-empty sets, the **lightest** edge crossing the cut belongs to some MST.
- **Cycle Property (Kruskal's intuition):** For any cycle in a graph, the **heaviest** edge strictly inside the cycle cannot be in any MST.

---

## 5. Practical Examples

### Example 1: Kruskal's Algorithm with Union-Find
- File: `example_01_kruskals_algorithm_with_union_find.py`
- Implements DSU with path compression and union by rank.
- Demonstrates both a connected graph MST and a disconnected Minimum Spanning Forest.

### Example 2: Prim's Algorithm with Min-Heap
- File: `example_02_prims_algorithm_with_min_heap.py`
- Grows the MST from any chosen starting vertex.
- Shows that changing the start vertex produces the exact same minimum total weight.

### Example 3: Min Cost to Connect All Points (LeetCode 1584)
- File: `example_03_min_cost_to_connect_all_points.py`
- Solves a complete Manhattan-distance geometric graph.
- Contrasts **Dense Array Prim's ($O(V^2)$ time, $O(V)$ space)** against **Kruskal's ($O(V^2 \log V)$ time, $O(V^2)$ space)**.

---

## 6. Output & Verification Walkthrough

```text
============================================================
1. Kruskal's MST on Connected Undirected Weighted Graph
============================================================
Connected?   : True
Total Weight : 14
MST Edges    :
  1 -- 2 (weight 1)
  1 -- 3 (weight 2)
  3 -- 4 (weight 2)
  0 -- 2 (weight 3)
  4 -- 5 (weight 6)

============================================================
LeetCode 1584: Min Cost to Connect All Points
============================================================
Points 1 : [[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]
  Dense Prim's Cost : 20
  Kruskal's Cost    : 20
```

---

## 7. In-Depth Code Explanation

### Why Dense Prim's Beats Heap Prim's on Complete Graphs
In a complete graph of $V$ vertices, there are $E = \frac{V(V-1)}{2} = \Theta(V^2)$ edges.
- Heap-based Prim's and Kruskal's both incur an extra $\log V$ factor: $O(V^2 \log V)$ and require $O(V^2)$ edge memory.
- Array-based Prim's keeps only a `min_dist[v]` array of length $V$ and computes Manhattan distance on the fly, achieving **$O(V^2)$ time and $O(V)$ space**.

---

## 8. Common Pitfalls & Mistakes

1. **Confusing MST with Shortest Path Tree (Dijkstra):**
   - **Dijkstra** minimizes the distance from a single source to each vertex individually.
   - **MST** minimizes the **sum of all edge weights** across the entire connected structure. They can produce completely different trees.
2. **Applying Standard MST to Directed Graphs:**
   - Kruskal's and Prim's work only on **undirected** graphs. Directed MST (minimum spanning arborescence) requires Edmonds'/Chu-Liu algorithm.
3. **Forgetting to Check `len(mst_edges) == V - 1`:**
   - On disconnected graphs, neither algorithm connects all vertices; always verify connectivity before treating the result as a spanning tree.
4. **In Prim's, Marking Vertices Visited at Push Time:**
   - Pushing a neighbor does not guarantee it was reached via its cheapest cut edge. Mark `visited.add(u)` only when **popped** from the heap.
5. **Forgetting Negative Weights Work Fine in MST:**
   - Unlike Dijkstra, both Kruskal's and Prim's handle negative edge weights natively with no modification!

---

## 9. 5 Practice Questions

1. **Min Cost to Connect All Points (LeetCode 1584):** Complete geometric graph MST.
2. **Connecting Cities With Minimum Cost (LeetCode 1135):** Classic Kruskal's MST returning `-1` if disconnected.
3. **Optimize Water Distribution in a Village (LeetCode 1168):** Add a virtual node `0` connected to each house with well-digging cost, then run MST.
4. **Find Critical and Pseudo-Critical Edges in MST (LeetCode 1489):** Test forcing/excluding each edge in Kruskal's to classify edges.
5. **Maximum Spanning Tree:** Negate edge weights (or sort descending) in Kruskal's to maximize total spanning tree weight.

---

## 10. 5 Real-World Interview Questions

1. **Q: What is the key difference between Prim's MST algorithm and Dijkstra's shortest path algorithm?**
   - **A:** Both use a greedy min-heap. Dijkstra ranks vertices by **cumulative distance from the source** (`dist[u] + w`), whereas Prim's ranks vertices solely by the **single edge weight** connecting them to the growing tree (`w`).

2. **Q: How do Kruskal's and Prim's compare in terms of when to use each?**
   - **A:** Use **Kruskal's** for sparse graphs or when edges are already provided as a list (and for disconnected spanning forests). Use **Prim's** (heap-based for sparse, array-based for dense/complete graphs like LeetCode 1584 where $E \approx V^2$).

3. **Q: Do Kruskal's and Prim's algorithms work with negative edge weights?**
   - **A:** Yes. The cut property relies purely on comparing edge weights across cuts, not summing path distances monotonically.

4. **Q: When is a Minimum Spanning Tree unique?**
   - **A:** Whenever all edge weights in the graph are **distinct**. If ties exist, multiple distinct MSTs may share the exact same minimum total weight.

5. **Q: How do you find a Maximum Spanning Tree?**
   - **A:** Sort edges in **descending** order in Kruskal's algorithm, or negate edge weights and run standard Kruskal's or Prim's.
