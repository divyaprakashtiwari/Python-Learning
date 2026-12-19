"""
Example 03: Floyd-Warshall All-Pairs Shortest Path Algorithm

Demonstrates:
1. All-pairs shortest distances using dynamic programming over intermediate vertices.
2. Negative cycle detection via negative diagonal entries (dist[i][i] < 0).
3. All-pairs path reconstruction using a `next_node` matrix.

Time Complexity: O(V^3)
Space Complexity: O(V^2)
"""

from typing import List, Optional, Tuple


INF = float("inf")


def floyd_warshall(
    num_vertices: int, edges: List[Tuple[int, int, int]]
) -> Tuple[List[List[float]], List[List[Optional[int]]], bool]:
    """Computes shortest paths between every pair of vertices (i, j)."""
    dist: List[List[float]] = [[INF] * num_vertices for _ in range(num_vertices)]
    next_node: List[List[Optional[int]]] = [
        [None] * num_vertices for _ in range(num_vertices)
    ]

    for i in range(num_vertices):
        dist[i][i] = 0
        next_node[i][i] = i

    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v] = w
            next_node[u][v] = v

    # Core DP: try every vertex k as an intermediate hop between i and j
    for k in range(num_vertices):
        for i in range(num_vertices):
            if dist[i][k] == INF:
                continue
            for j in range(num_vertices):
                if dist[k][j] == INF:
                    continue
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    next_node[i][j] = next_node[i][k]

    has_negative_cycle = any(dist[i][i] < 0 for i in range(num_vertices))
    return dist, next_node, has_negative_cycle


def reconstruct_path(
    next_node: List[List[Optional[int]]], u: int, v: int
) -> List[int]:
    """Rebuilds shortest path from u to v using the next_node matrix."""
    if next_node[u][v] is None:
        return []
    path = [u]
    while u != v:
        nxt = next_node[u][v]
        if nxt is None:
            return []
        u = nxt
        path.append(u)
    return path


def print_matrix(dist: List[List[float]]) -> None:
    n = len(dist)
    header = "     " + " ".join(f"{j:>5}" for j in range(n))
    print(header)
    for i in range(n):
        row = " ".join("  INF" if dist[i][j] == INF else f"{int(dist[i][j]):>5}" for j in range(n))
        print(f"  {i}: {row}")


def main() -> None:
    print("=" * 60)
    print("1. Floyd-Warshall All-Pairs Shortest Path Matrix")
    print("=" * 60)

    edges = [
        (0, 1, 3),
        (0, 3, 7),
        (1, 0, 8),
        (1, 2, 2),
        (2, 0, 5),
        (2, 3, 1),
        (3, 0, 2),
    ]
    dist, nxt, has_neg = floyd_warshall(num_vertices=4, edges=edges)
    print(f"Negative cycle detected? : {has_neg}")
    print("\nAll-Pairs Shortest Distance Matrix:")
    print_matrix(dist)

    print("\nSelected Shortest Paths:")
    for u, v in [(0, 2), (1, 3), (3, 2)]:
        path = reconstruct_path(nxt, u, v)
        print(f"  {u} -> {v}: dist = {int(dist[u][v])} | path = {' -> '.join(map(str, path))}")

    print("\n" + "=" * 60)
    print("2. Negative Cycle Detection via Diagonal Entries")
    print("=" * 60)

    neg_edges = [(0, 1, 2), (1, 2, -5), (2, 0, 1)]
    dist_neg, _, has_neg2 = floyd_warshall(num_vertices=3, edges=neg_edges)
    print(f"Negative cycle detected? : {has_neg2}")
    print(f"Diagonal entries         : {[int(dist_neg[i][i]) for i in range(3)]}")


if __name__ == "__main__":
    main()
