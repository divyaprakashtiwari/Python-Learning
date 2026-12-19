"""
Example 02: Directed Graph Cycle Detection (3-Coloring DFS and Kahn's Algorithm)

Demonstrates:
1. 3-Coloring DFS (White=0, Gray=1, Black=2):
   - Back-edge detection when a Gray node is encountered.
2. Kahn's Algorithm (Indegree BFS):
   - If count of topologically processed nodes < total vertices, a cycle exists.
3. Directed cycle path reconstruction.

Time Complexity: O(V + E)
Space Complexity: O(V)
"""

from collections import deque
from typing import Dict, List, Optional, Tuple


class DirectedCycleDetector:
    WHITE = 0  # Unvisited
    GRAY = 1   # Visiting (currently in recursion call stack)
    BLACK = 2  # Visited (fully explored)

    def __init__(self, num_nodes: int, adj: Dict[int, List[int]]) -> None:
        self.n = num_nodes
        self.adj = adj

    def has_cycle_three_color(self) -> Tuple[bool, Optional[List[int]]]:
        """Detects directed cycle using 3-color DFS and extracts cycle path."""
        color = [self.WHITE] * self.n
        parent: List[Optional[int]] = [None] * self.n
        cycle_start: Optional[int] = None
        cycle_end: Optional[int] = None

        def _dfs(u: int) -> bool:
            nonlocal cycle_start, cycle_end
            color[u] = self.GRAY

            for v in self.adj.get(u, []):
                if color[v] == self.GRAY:
                    # Found a back-edge from u to an ancestor v
                    cycle_start = v
                    cycle_end = u
                    return True
                elif color[v] == self.WHITE:
                    parent[v] = u
                    if _dfs(v):
                        return True

            color[u] = self.BLACK
            return False

        for node in range(self.n):
            if color[node] == self.WHITE:
                if _dfs(node):
                    # Reconstruct cycle from cycle_end back to cycle_start
                    path = []
                    curr = cycle_end
                    while curr is not None and curr != cycle_start:
                        path.append(curr)
                        curr = parent[curr]
                    path.append(cycle_start)
                    path.reverse()
                    path.append(cycle_start)  # Close cycle loop
                    return True, path

        return False, None

    def has_cycle_kahns(self) -> bool:
        """Cycle detection in directed graph using Kahn's algorithm (indegree BFS)."""
        indegree = [0] * self.n
        for u in range(self.n):
            for v in self.adj.get(u, []):
                indegree[v] += 1

        queue: deque[int] = deque([i for i in range(self.n) if indegree[i] == 0])
        processed_count = 0

        while queue:
            node = queue.popleft()
            processed_count += 1

            for neighbor in self.adj.get(node, []):
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        # If processed_count < total vertices, remaining nodes are locked in cycles
        return processed_count < self.n


def main() -> None:
    print("=" * 60)
    print("1. Directed Graph with Cycle (0 -> 1 -> 2 -> 0)")
    print("=" * 60)

    # Graph 1:
    # 0 -> 1 -> 2 -> 0 (cycle)
    # 2 -> 3
    adj_with_cycle = {
        0: [1],
        1: [2],
        2: [0, 3],
        3: [],
    }
    detector1 = DirectedCycleDetector(num_nodes=4, adj=adj_with_cycle)
    has_cycle_1, cycle_path_1 = detector1.has_cycle_three_color()
    kahn_cycle_1 = detector1.has_cycle_kahns()

    print("Graph 1 adjacency:", adj_with_cycle)
    print(f"  3-Coloring DFS Has Cycle : {has_cycle_1}")
    if cycle_path_1:
        print(f"  Cycle Reconstructed      : {' -> '.join(map(str, cycle_path_1))}")
    print(f"  Kahn's BFS Has Cycle     : {kahn_cycle_1}")

    print("\n" + "=" * 60)
    print("2. Directed Acyclic Graph (DAG: 0 -> 1, 0 -> 2, 1 -> 3, 2 -> 3)")
    print("=" * 60)

    adj_dag = {
        0: [1, 2],
        1: [3],
        2: [3],
        3: [],
    }
    detector2 = DirectedCycleDetector(num_nodes=4, adj=adj_dag)
    has_cycle_2, cycle_path_2 = detector2.has_cycle_three_color()
    kahn_cycle_2 = detector2.has_cycle_kahns()

    print("Graph 2 adjacency:", adj_dag)
    print(f"  3-Coloring DFS Has Cycle : {has_cycle_2}")
    print(f"  Kahn's BFS Has Cycle     : {kahn_cycle_2}")


if __name__ == "__main__":
    main()
