"""
Example 01: Kruskal's Algorithm for Minimum Spanning Tree (with Union-Find)

Demonstrates:
1. Sorting edges in ascending order of weight.
2. Greedily adding the lightest edge that does not create a cycle using DSU.
3. Detecting disconnected graphs when selected edge count != V - 1.

Time Complexity: O(E log E) (dominated by sorting edges)
Space Complexity: O(V + E)
"""

from typing import List, Tuple


class DisjointSet:
    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            self.parent[rx] = ry
        elif self.rank[rx] > self.rank[ry]:
            self.parent[ry] = rx
        else:
            self.parent[ry] = rx
            self.rank[rx] += 1
        return True


def kruskal_mst(
    num_vertices: int, edges: List[Tuple[int, int, int]]
) -> Tuple[int, List[Tuple[int, int, int]], bool]:
    """Computes MST using Kruskal's algorithm.

    Each edge is (u, v, weight).
    Returns: (total_weight, mst_edges, is_connected)
    """
    sorted_edges = sorted(edges, key=lambda e: e[2])
    dsu = DisjointSet(num_vertices)
    mst_edges: List[Tuple[int, int, int]] = []
    total_weight = 0

    for u, v, w in sorted_edges:
        if dsu.union(u, v):
            mst_edges.append((u, v, w))
            total_weight += w
            if len(mst_edges) == num_vertices - 1:
                break

    is_connected = len(mst_edges) == num_vertices - 1
    return total_weight, mst_edges, is_connected


def main() -> None:
    print("=" * 60)
    print("1. Kruskal's MST on Connected Undirected Weighted Graph")
    print("=" * 60)

    edges = [
        (0, 1, 4),
        (0, 2, 3),
        (1, 2, 1),
        (1, 3, 2),
        (2, 3, 4),
        (3, 4, 2),
        (4, 5, 6),
    ]
    total, mst, connected = kruskal_mst(num_vertices=6, edges=edges)
    print(f"Connected?   : {connected}")
    print(f"Total Weight : {total}")
    print("MST Edges    :")
    for u, v, w in mst:
        print(f"  {u} -- {v} (weight {w})")

    print("\n" + "=" * 60)
    print("2. Kruskal's on Disconnected Graph (Minimum Spanning Forest)")
    print("=" * 60)

    disconnected_edges = [(0, 1, 2), (1, 2, 3), (3, 4, 5)]
    total2, mst2, connected2 = kruskal_mst(num_vertices=5, edges=disconnected_edges)
    print(f"Connected?   : {connected2} (only {len(mst2)} of {5 - 1} edges)")
    print(f"Forest Weight: {total2}")
    print(f"Forest Edges : {mst2}")


if __name__ == "__main__":
    main()
