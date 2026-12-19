"""
Example 03: Cycle Detection via Disjoint Set Union (Union-Find) and Redundant Connection

Demonstrates:
1. Disjoint Set Union (DSU) data structure with:
   - Path compression (find operation).
   - Union by rank (tree balancing).
2. Online cycle detection in an undirected edge stream.
3. LeetCode 684: Redundant Connection (finding the edge that completes a cycle).

Time Complexity: O(E * alpha(V)) where alpha is the inverse Ackermann function (nearly O(1)).
Space Complexity: O(V) for parent and rank arrays.
"""

from typing import List, Optional, Tuple


class DisjointSetUnion:
    def __init__(self, size: int) -> None:
        self.parent = list(range(size))
        self.rank = [0] * size

    def find(self, i: int) -> int:
        """Finds representative of set containing element i with path compression."""
        if self.parent[i] != i:
            self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i: int, j: int) -> bool:
        """Unites sets containing i and j. Returns False if already in the same set (cycle)."""
        root_i = self.find(i)
        root_j = self.find(j)

        if root_i == root_j:
            return False  # Already connected -> cycle detected!

        # Union by rank
        if self.rank[root_i] < self.rank[root_j]:
            self.parent[root_i] = root_j
        elif self.rank[root_i] > self.rank[root_j]:
            self.parent[root_j] = root_i
        else:
            self.parent[root_j] = root_i
            self.rank[root_i] += 1

        return True


class RedundantConnectionSolver:
    @staticmethod
    def find_redundant_connection(edges: List[List[int]]) -> Optional[List[int]]:
        """Finds the edge that can be removed to yield an acyclic tree (LeetCode 684).

        Vertices are 1-indexed.
        """
        n = len(edges)
        dsu = DisjointSetUnion(n + 1)

        for u, v in edges:
            if not dsu.union(u, v):
                # u and v already shared the same root -> this edge creates a cycle
                return [u, v]

        return None


def main() -> None:
    print("=" * 60)
    print("1. Online Edge Stream Cycle Detection using DSU")
    print("=" * 60)

    # Edge stream: (0, 1), (1, 2), (2, 3), (3, 0) -> (3, 0) creates cycle
    edges = [(0, 1), (1, 2), (2, 3), (3, 0), (3, 4)]
    dsu = DisjointSetUnion(5)

    print("Processing edges one by one:")
    for u, v in edges:
        success = dsu.union(u, v)
        if success:
            print(f"  Added edge ({u}, {v}) -> No cycle formed.")
        else:
            print(f"  FAILED to add edge ({u}, {v}) -> CYCLE DETECTED! (Both share root {dsu.find(u)})")

    print("\n" + "=" * 60)
    print("2. LeetCode 684: Redundant Connection")
    print("=" * 60)

    # Graph with vertices 1 through 5
    # Edges: [[1, 2], [1, 3], [2, 3]] -> [2, 3] creates cycle
    sample1 = [[1, 2], [1, 3], [2, 3]]
    redundant1 = RedundantConnectionSolver.find_redundant_connection(sample1)
    print("Graph 1 Edges:", sample1)
    print("Redundant Edge to Remove:", redundant1)

    # Sample 2: [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]
    sample2 = [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]
    redundant2 = RedundantConnectionSolver.find_redundant_connection(sample2)
    print("\nGraph 2 Edges:", sample2)
    print("Redundant Edge to Remove:", redundant2)


if __name__ == "__main__":
    main()
