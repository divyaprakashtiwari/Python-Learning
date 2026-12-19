"""
Example 01: Cycle Detection in Undirected Graphs (DFS and BFS)

Demonstrates:
1. Cycle detection using Depth-First Search with parent pointer tracking.
2. Cycle detection using Breadth-First Search with (node, parent) queue tuples.
3. Cycle path reconstruction when a cycle is discovered.
4. Handling disconnected graphs across all components.

Time Complexity: O(V + E)
Space Complexity: O(V) for visited set, parent map, and recursion/queue storage.
"""

from collections import deque
from typing import Dict, List, Optional, Tuple


class UndirectedCycleDetector:
    def __init__(self, adj: Dict[int, List[int]], vertices: List[int]) -> None:
        self.adj = adj
        self.vertices = vertices

    def has_cycle_dfs(self) -> Tuple[bool, Optional[List[int]]]:
        """Detects if an undirected graph contains a cycle using DFS.

        Returns (True, cycle_path) or (False, None).
        """
        visited: Dict[int, bool] = {v: False for v in self.vertices}
        parent: Dict[int, Optional[int]] = {v: None for v in self.vertices}
        cycle_edges: List[Tuple[int, int]] = []

        def _dfs(u: int, p: Optional[int]) -> bool:
            visited[u] = True
            parent[u] = p

            for v in sorted(self.adj.get(u, [])):
                if not visited[v]:
                    if _dfs(v, u):
                        return True
                elif v != p:
                    # Visited neighbor that is not the direct parent indicates a cycle
                    cycle_edges.append((u, v))
                    return True
            return False

        for node in self.vertices:
            if not visited[node]:
                if _dfs(node, None):
                    # Reconstruct cycle path from u and v
                    u, v = cycle_edges[0]
                    path: List[int] = [v, u]
                    curr = parent[u]
                    while curr is not None and curr != v:
                        path.append(curr)
                        curr = parent[curr]
                    path.append(v)
                    return True, path

        return False, None

    def has_cycle_bfs(self) -> bool:
        """Detects if an undirected graph contains a cycle using BFS."""
        visited: Dict[int, bool] = {v: False for v in self.vertices}

        for start in self.vertices:
            if not visited[start]:
                queue: deque[Tuple[int, Optional[int]]] = deque([(start, None)])
                visited[start] = True

                while queue:
                    node, par = queue.popleft()
                    for neighbor in self.adj.get(node, []):
                        if not visited[neighbor]:
                            visited[neighbor] = True
                            queue.append((neighbor, node))
                        elif neighbor != par:
                            return True
        return False


def main() -> None:
    print("=" * 60)
    print("1. Undirected Cycle Detection via DFS & BFS")
    print("=" * 60)

    # Graph 1: Contains cycle (1 - 2 - 4 - 3 - 1)
    #   1 --- 2
    #   |     |
    #   3 --- 4
    graph1_adj = {
        1: [2, 3],
        2: [1, 4],
        3: [1, 4],
        4: [2, 3],
    }
    detector1 = UndirectedCycleDetector(graph1_adj, [1, 2, 3, 4])
    has_c1_dfs, path1 = detector1.has_cycle_dfs()
    has_c1_bfs = detector1.has_cycle_bfs()

    print("Graph 1 (Square with cycle):")
    print(f"  DFS Detected Cycle : {has_c1_dfs}")
    if path1:
        print(f"  Cycle Path Found   : {' -> '.join(map(str, path1))}")
    print(f"  BFS Detected Cycle : {has_c1_bfs}")

    print("\n" + "=" * 60)
    print("2. Acyclic Undirected Graph (Tree Forest)")
    print("=" * 60)

    # Graph 2: Acyclic tree
    #   10 --- 20 --- 30
    #   |
    #   40
    graph2_adj = {
        10: [20, 40],
        20: [10, 30],
        30: [20],
        40: [10],
    }
    detector2 = UndirectedCycleDetector(graph2_adj, [10, 20, 30, 40])
    has_c2_dfs, _ = detector2.has_cycle_dfs()
    has_c2_bfs = detector2.has_cycle_bfs()

    print("Graph 2 (Tree):")
    print(f"  DFS Detected Cycle : {has_c2_dfs}")
    print(f"  BFS Detected Cycle : {has_c2_bfs}")


if __name__ == "__main__":
    main()
