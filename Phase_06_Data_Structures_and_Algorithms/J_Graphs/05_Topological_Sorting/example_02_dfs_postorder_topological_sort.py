"""
Example 02: Topological Sorting using DFS Post-Order Traversal

Demonstrates:
1. Recursive 3-color DFS post-order topological sort (detects cycles too).
2. Iterative DFS topological sort using an explicit stack.
3. Verification that every edge (u -> v) satisfies pos[u] < pos[v].

Time Complexity: O(V + E)
Space Complexity: O(V + E)
"""

from typing import Dict, List, Optional, Tuple


class DFSTopologicalSort:
    UNVISITED = 0
    VISITING = 1
    VISITED = 2

    def __init__(self, num_vertices: int, edges: List[Tuple[int, int]]) -> None:
        self.n = num_vertices
        self.adj: Dict[int, List[int]] = {i: [] for i in range(num_vertices)}
        for u, v in edges:
            self.adj[u].append(v)

    def sort_recursive(self) -> Optional[List[int]]:
        """Returns topological order via DFS finish times, or None if cycle exists."""
        state = [self.UNVISITED] * self.n
        post_order: List[int] = []

        def _dfs(u: int) -> bool:
            state[u] = self.VISITING
            for v in sorted(self.adj[u]):
                if state[v] == self.VISITING:
                    return False  # Back-edge -> cycle
                if state[v] == self.UNVISITED:
                    if not _dfs(v):
                        return False
            state[u] = self.VISITED
            post_order.append(u)
            return True

        for node in range(self.n):
            if state[node] == self.UNVISITED:
                if not _dfs(node):
                    return None

        post_order.reverse()
        return post_order

    def sort_iterative(self) -> Optional[List[int]]:
        """Iterative post-order DFS topological sort to avoid RecursionError."""
        state = [self.UNVISITED] * self.n
        post_order: List[int] = []

        for start in range(self.n):
            if state[start] != self.UNVISITED:
                continue

            # Stack holds (node, next_neighbor_index)
            stack: List[Tuple[int, int]] = [(start, 0)]
            state[start] = self.VISITING

            while stack:
                u, idx = stack[-1]
                neighbors = sorted(self.adj[u])
                if idx < len(neighbors):
                    stack[-1] = (u, idx + 1)
                    v = neighbors[idx]
                    if state[v] == self.VISITING:
                        return None  # Cycle detected
                    if state[v] == self.UNVISITED:
                        state[v] = self.VISITING
                        stack.append((v, 0))
                else:
                    state[u] = self.VISITED
                    post_order.append(u)
                    stack.pop()

        post_order.reverse()
        return post_order

    def is_valid_order(self, order: List[int]) -> bool:
        """Checks whether every directed edge u -> v has u before v."""
        if len(order) != self.n:
            return False
        position = {node: idx for idx, node in enumerate(order)}
        for u in self.adj:
            for v in self.adj[u]:
                if position[u] >= position[v]:
                    return False
        return True


def main() -> None:
    print("=" * 60)
    print("1. DFS Post-Order Topological Sort (DAG)")
    print("=" * 60)

    edges = [(5, 2), (5, 0), (4, 0), (4, 1), (2, 3), (3, 1)]
    topo = DFSTopologicalSort(num_vertices=6, edges=edges)

    rec_order = topo.sort_recursive()
    iter_order = topo.sort_iterative()

    print("Directed Edges           :", edges)
    print("Recursive DFS Order      :", rec_order)
    print("Recursive Order Valid?   :", rec_order is not None and topo.is_valid_order(rec_order))
    print("Iterative DFS Order      :", iter_order)
    print("Iterative Order Valid?   :", iter_order is not None and topo.is_valid_order(iter_order))

    print("\n" + "=" * 60)
    print("2. Cycle Detection in DFS Topological Sort")
    print("=" * 60)

    cyclic = DFSTopologicalSort(num_vertices=3, edges=[(0, 1), (1, 2), (2, 0)])
    print("Recursive on Cyclic Graph:", cyclic.sort_recursive())
    print("Iterative on Cyclic Graph:", cyclic.sort_iterative())


if __name__ == "__main__":
    main()
