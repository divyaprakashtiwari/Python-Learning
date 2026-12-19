"""
Example 01: Topological Sorting using Kahn's Algorithm (Indegree BFS)

Demonstrates:
1. Standard Kahn's algorithm producing a valid topological ordering of a DAG.
2. Lexicographically smallest topological ordering using a min-heap (heapq).
3. Automatic cycle detection when the output contains fewer than V nodes.

Time Complexity:
- Standard BFS: O(V + E)
- Lexicographically smallest (heap): O((V + E) log V)
Space Complexity: O(V + E)
"""

from collections import deque
import heapq
from typing import Dict, List, Optional


class KahnsTopologicalSort:
    def __init__(self, num_vertices: int, edges: List[tuple[int, int]]) -> None:
        self.n = num_vertices
        self.adj: Dict[int, List[int]] = {i: [] for i in range(num_vertices)}
        self.indegree: List[int] = [0] * num_vertices

        for u, v in edges:
            self.adj[u].append(v)
            self.indegree[v] += 1

    def sort_bfs(self) -> Optional[List[int]]:
        """Returns a topological ordering using FIFO queue, or None if a cycle exists."""
        indeg = self.indegree[:]
        queue: deque[int] = deque(i for i in range(self.n) if indeg[i] == 0)
        order: List[int] = []

        while queue:
            u = queue.popleft()
            order.append(u)
            for v in self.adj[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    queue.append(v)

        if len(order) != self.n:
            return None  # Cycle detected
        return order

    def sort_lexicographical(self) -> Optional[List[int]]:
        """Returns the lexicographically smallest topological ordering using a min-heap."""
        indeg = self.indegree[:]
        min_heap: List[int] = [i for i in range(self.n) if indeg[i] == 0]
        heapq.heapify(min_heap)
        order: List[int] = []

        while min_heap:
            u = heapq.heappop(min_heap)
            order.append(u)
            for v in self.adj[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    heapq.heappush(min_heap, v)

        if len(order) != self.n:
            return None
        return order


def main() -> None:
    print("=" * 60)
    print("1. Standard Kahn's Algorithm (Indegree BFS)")
    print("=" * 60)

    # DAG representing build steps:
    # 5 -> 2 -> 3 -> 1
    # 5 -> 0
    # 4 -> 0
    # 4 -> 1
    edges = [(5, 2), (5, 0), (4, 0), (4, 1), (2, 3), (3, 1)]
    solver = KahnsTopologicalSort(num_vertices=6, edges=edges)

    print("Directed Edges           :", edges)
    print("Initial Indegrees        :", solver.indegree)
    print("Kahn's BFS Order         :", solver.sort_bfs())
    print("Lexicographical Min Order:", solver.sort_lexicographical())

    print("\n" + "=" * 60)
    print("2. Cycle Detection with Kahn's Algorithm")
    print("=" * 60)

    cyclic_edges = [(0, 1), (1, 2), (2, 0), (2, 3)]
    cyclic_solver = KahnsTopologicalSort(num_vertices=4, edges=cyclic_edges)
    result = cyclic_solver.sort_bfs()
    print("Cyclic Edges             :", cyclic_edges)
    print("Topological Sort Result  :", result, "(None means cycle detected)")


if __name__ == "__main__":
    main()
