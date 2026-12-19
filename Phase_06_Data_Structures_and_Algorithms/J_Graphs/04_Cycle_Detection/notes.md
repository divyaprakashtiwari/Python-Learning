# Topic 04: Cycle Detection

Cycle detection is a fundamental graph problem that determines whether a graph contains a closed path starting and ending at the same vertex. Because undirected and directed graphs have different structural semantics, they require distinct cycle-detection strategies.

---

## 1. Introduction to Cycle Detection

A **cycle** is a non-empty trail in which the only repeated vertices are the first and last vertices.
- In an **undirected graph**, a cycle requires at least 3 vertices (for simple graphs without self-loops or parallel edges). Traversal simply ignores the edge leading directly back to the immediate parent.
- In a **directed graph**, following edges must respect orientation. A diamond (`A -> B -> D`, `A -> C -> D`) is **not** a cycle because no vertex can be reached from itself along directed edges.

### Core Complexity
- **DFS / BFS (Undirected & Directed):** Time $O(V + E)$, Space $O(V)$.
- **Disjoint Set Union (Undirected only):** Time $O(E \cdot \alpha(V)) \approx O(E)$, Space $O(V)$.

---

## 2. Why Use Cycle Detection & Real-World Applications

1. **Deadlock Detection in Operating Systems:** Detecting circular waits in resource-allocation graphs.
2. **Build Systems & Dependency Validation:** Ensuring package managers, compilers, or Makefiles form a valid DAG without circular imports.
3. **Course Prerequisite Scheduling:** Determining whether a valid order exists to complete all courses (Course Schedule I).
4. **Network Topology Validation:** Checking spanning trees in Ethernet (STP) to prevent broadcast storms.
5. **Spreadsheet Formula Validation:** Catching circular references (e.g., cell A1 depends on B1 and B1 depends on A1).

---

## 3. Syntax and Core Strategies

### Undirected Cycle Detection (DFS with Parent)
```python
def has_cycle_dfs(u: int, parent: int, adj: dict, visited: set) -> bool:
    visited.add(u)
    for v in adj[u]:
        if v not in visited:
            if has_cycle_dfs(v, u, adj, visited):
                return True
        elif v != parent:
            return True
    return False
```

### Directed Cycle Detection (3-Color DFS)
```python
# 0 = WHITE (unvisited), 1 = GRAY (in recursion stack), 2 = BLACK (finished)
def has_cycle_directed(u: int, adj: dict, color: list) -> bool:
    color[u] = 1
    for v in adj[u]:
        if color[v] == 1:
            return True  # Back-edge found
        if color[v] == 0 and has_cycle_directed(v, adj, color):
            return True
    color[u] = 2
    return False
```

### Disjoint Set Union (Undirected Edge Stream)
```python
def union(x: int, y: int) -> bool:
    rx, ry = find(x), find(y)
    if rx == ry:
        return False  # Already connected -> cycle!
    parent[ry] = rx
    return True
```

---

## 4. Comparing Cycle Detection Methods

| Algorithm | Graph Type | Handles Streaming Edges? | Extracts Cycle Path? | Time Complexity |
| :--- | :--- | :--- | :--- | :--- |
| **DFS + Parent** | Undirected | No | Yes | $O(V + E)$ |
| **BFS + Parent** | Undirected | No | Yes (with parent map) | $O(V + E)$ |
| **3-Color DFS** | Directed | No | Yes (back-edge trace) | $O(V + E)$ |
| **Kahn's BFS** | Directed | No | No (count check only) | $O(V + E)$ |
| **Union-Find (DSU)** | Undirected | Yes | No (detects edge) | $O(E \cdot \alpha(V))$ |

---

## 5. Practical Examples

### Example 1: Undirected Cycle Detection (DFS & BFS)
- File: `example_01_undirected_cycle_bfs_and_dfs.py`
- Uses parent tracking in both recursive DFS and queue-based BFS.
- Reconstructs and prints the exact cycle path when found.
- Tests both a cyclic square graph and an acyclic tree graph.

### Example 2: Directed Cycle Detection (3-Color DFS & Kahn's BFS)
- File: `example_02_directed_cycle_three_colors_dfs.py`
- Implements White/Gray/Black vertex coloring to detect back-edges and extract directed cycles.
- Compares with Kahn's indegree BFS algorithm (`processed_count < V`).
- Verifies behavior on a cyclic directed graph and a diamond DAG.

### Example 3: Cycle Detection via Disjoint Set Union (DSU)
- File: `example_03_cycle_detection_disjoint_set_union.py`
- Implements Union-Find with path compression and union by rank.
- Demonstrates online cycle detection over an edge stream.
- Solves **Redundant Connection (LeetCode 684)**.

---

## 6. Output & Verification Walkthrough

```text
============================================================
1. Undirected Cycle Detection via DFS & BFS
============================================================
Graph 1 (Square with cycle):
  DFS Detected Cycle : True
  Cycle Path Found   : 1 -> 3 -> 4 -> 2 -> 1
  BFS Detected Cycle : True

============================================================
1. Directed Graph with Cycle (0 -> 1 -> 2 -> 0)
============================================================
Graph 1 adjacency: {0: [1], 1: [2], 2: [0, 3], 3: []}
  3-Coloring DFS Has Cycle : True
  Cycle Reconstructed      : 0 -> 1 -> 2 -> 0
  Kahn's BFS Has Cycle     : True

============================================================
2. LeetCode 684: Redundant Connection
============================================================
Graph 1 Edges: [[1, 2], [1, 3], [2, 3]]
Redundant Edge to Remove: [2, 3]
```

---

## 7. In-Depth Code Explanation

### Why Simple `visited` Fails for Directed Graphs
Consider the diamond DAG: `0 -> 1 -> 3` and `0 -> 2 -> 3`.
When DFS visits `0 -> 1 -> 3`, node `3` is marked visited and finishes. Next, DFS explores `0 -> 2 -> 3`. Even though `3` is already visited, it is **not** on the active recursion stack. Therefore, `(2, 3)` is a **cross/forward edge**, not a back-edge, and there is no cycle.
Using three colors separates:
- **GRAY (`1`):** currently on the call stack (active ancestor -> cycle if hit).
- **BLACK (`2`):** completely finished exploring all descendants (safe to revisit).

### Why Path Compression + Union by Rank Matter
Without balancing, repeated unions can form a linked list of depth $O(V)$. Combining **path compression** (flattening trees during `find`) and **union by rank** (attaching shorter trees under taller roots) guarantees amortized $O(\alpha(V))$ per operation, where $\alpha(V) \le 4$ for all practical inputs.

---

## 8. Common Pitfalls & Mistakes

1. **Using Undirected Logic on Directed Graphs:**
   - Checking only `visited[v] and v != parent` produces false positives on directed diamonds (DAGs).
2. **Using Union-Find on Directed Graphs:**
   - DSU treats edges symmetrically (`union(u, v)` == `union(v, u)`), so it cannot distinguish directed cycles from DAG diamonds.
3. **Forgetting Disconnected Components:**
   - Always iterate over every vertex `0..V-1` and start DFS/BFS if unvisited; cycles can hide in separate components.
4. **Resetting `parent` / Failing to Handle Self-Loops or Parallel Edges:**
   - In an undirected graph, a self-loop `(u, u)` is immediately a cycle (`u == u`), and parallel edges between the same two vertices form a 2-cycle.
5. **Recursion Limit in Deep Directed Graphs:**
   - For graphs with $V \ge 10^5$, recursive DFS may hit `RecursionError`. Kahn's BFS algorithm is iterative and avoids stack overflow entirely.

---

## 9. 5 Practice Questions

1. **Course Schedule (LeetCode 207):** Given `numCourses` and `[course, prereq]` pairs, determine if you can finish all courses (directed cycle detection).
2. **Find Eventual Safe States (LeetCode 802):** Return all nodes in a directed graph that do not eventually lead into a cycle.
3. **Redundant Connection II (LeetCode 685):** Find the single redundant directed edge that restores a rooted tree (handles both indegree-2 nodes and cycles).
4. **Graph Valid Tree (LeetCode 261):** Check that an undirected graph is connected and has zero cycles (equivalently connected with exactly `n - 1` edges).
5. **Detect Cycles in 2D Grid (LeetCode 1559):** Determine if a 2D character grid contains a cycle of length $\ge 4$ of identical characters.

---

## 10. 5 Real-World Interview Questions

1. **Q: Why does a 2-state visited set work for undirected cycle detection, while directed graphs need 3 states?**
   - **A:** In undirected graphs, edges are bidirectional, so any visited vertex other than the immediate parent implies an alternate path already exists between them, forming a cycle. In directed graphs, an already-visited node might belong to a finished branch (cross/forward edge) with no path back to the current vertex; only a node still on the current recursion stack (GRAY) confirms a back-edge and therefore a cycle.

2. **Q: How does Kahn's algorithm detect a cycle in a directed graph?**
   - **A:** Kahn's repeatedly removes nodes with indegree 0 and decrements their neighbors' indegrees. Nodes inside a cycle (or reachable only from a cycle) never reach indegree 0, so the algorithm terminates with `processed_count < V`.

3. **Q: When would you prefer Union-Find over DFS for cycle detection?**
   - **A:** When the graph is undirected and edges arrive incrementally (streaming) or when building a Minimum Spanning Tree (Kruskal's algorithm), because DSU checks connectivity in amortized nearly constant $O(\alpha(V))$ time per edge without storing or re-traversing adjacency lists.

4. **Q: How do you reconstruct the exact vertices forming a detected cycle?**
   - **A:** Maintain a `parent` map during DFS. When a back-edge `(u, v)` is encountered (where `v` is GRAY in directed graphs or `v != parent[u]` in undirected graphs), walk backward from `u` via `parent[curr]` until reaching `v`, then reverse the collected path (for directed graphs) and close it with `v`.

5. **Q: Does BFS detect cycles in directed graphs using a parent check?**
   - **A:** No, standard BFS with a parent check fails on directed graphs for the same reason 2-state DFS fails (cross edges in DAGs). For directed BFS cycle detection, use **Kahn's Algorithm** (indegree peeling) instead.
