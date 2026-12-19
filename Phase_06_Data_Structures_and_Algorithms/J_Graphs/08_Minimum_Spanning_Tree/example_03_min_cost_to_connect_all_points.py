"""
Example 03: Min Cost to Connect All Points (LeetCode 1584)

Demonstrates:
1. Solving a complete geometric graph (Manhattan distance between 2D points)
   without explicitly materializing all O(V^2) edges in memory.
2. Comparing O(V^2) array-based Prim's (optimal for dense/complete graphs)
   against heap-based Kruskal's algorithm.

Time Complexity:
- Dense Prim's (array): O(V^2) time, O(V) space -- fastest on complete graphs!
- Kruskal's: O(V^2 log V) time, O(V^2) space
"""

from typing import List, Tuple


def manhattan(p1: List[int], p2: List[int]) -> int:
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])


def min_cost_connect_points_dense_prim(points: List[List[int]]) -> int:
    """LeetCode 1584: Optimal O(V^2) Prim's algorithm for a complete graph."""
    n = len(points)
    in_mst = [False] * n
    min_dist = [float("inf")] * n
    min_dist[0] = 0
    total_cost = 0

    for _ in range(n):
        # Pick the unvisited vertex with the smallest connection cost
        u = -1
        best = float("inf")
        for i in range(n):
            if not in_mst[i] and min_dist[i] < best:
                best = min_dist[i]
                u = i

        in_mst[u] = True
        total_cost += int(best)

        # Relax distances from u to all remaining unvisited points
        for v in range(n):
            if not in_mst[v]:
                d = manhattan(points[u], points[v])
                if d < min_dist[v]:
                    min_dist[v] = d

    return total_cost


def min_cost_connect_points_kruskal(points: List[List[int]]) -> int:
    """Alternative Kruskal's solution for cross-verification."""
    n = len(points)
    parent = list(range(n))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    edges: List[Tuple[int, int, int]] = []
    for i in range(n):
        for j in range(i + 1, n):
            edges.append((manhattan(points[i], points[j]), i, j))
    edges.sort()

    total_cost = 0
    edges_used = 0
    for w, u, v in edges:
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            total_cost += w
            edges_used += 1
            if edges_used == n - 1:
                break

    return total_cost


def main() -> None:
    print("=" * 60)
    print("LeetCode 1584: Min Cost to Connect All Points")
    print("=" * 60)

    points1 = [[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]
    cost_prim1 = min_cost_connect_points_dense_prim(points1)
    cost_kruskal1 = min_cost_connect_points_kruskal(points1)
    print("Points 1 :", points1)
    print(f"  Dense Prim's Cost : {cost_prim1}")
    print(f"  Kruskal's Cost    : {cost_kruskal1}")

    points2 = [[3, 12], [-2, 5], [-4, 1]]
    cost_prim2 = min_cost_connect_points_dense_prim(points2)
    cost_kruskal2 = min_cost_connect_points_kruskal(points2)
    print("\nPoints 2 :", points2)
    print(f"  Dense Prim's Cost : {cost_prim2}")
    print(f"  Kruskal's Cost    : {cost_kruskal2}")


if __name__ == "__main__":
    main()
