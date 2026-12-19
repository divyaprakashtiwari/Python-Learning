"""
Example 02: Bellman-Ford Shortest Path and Negative Cycle Detection

Demonstrates:
1. Single-source shortest paths supporting negative edge weights.
2. Early termination optimization when no edge relaxes in a pass.
3. Detection of reachable negative weight cycles on the V-th pass.
4. Shortest path reconstruction using a predecessor array.

Time Complexity: O(V * E)
Space Complexity: O(V)
"""

from typing import List, Optional, Tuple


def bellman_ford(
    num_vertices: int, edges: List[Tuple[int, int, int]], source: int
) -> Tuple[Optional[List[float]], List[Optional[int]], bool]:
    """Runs Bellman-Ford from source.

    Returns: (distances, parents, has_negative_cycle)
    If a negative cycle reachable from source exists, distances is None.
    """
    dist: List[float] = [float("inf")] * num_vertices
    parent: List[Optional[int]] = [None] * num_vertices
    dist[source] = 0

    # Relax all edges up to V - 1 times
    for _ in range(num_vertices - 1):
        updated = False
        for u, v, w in edges:
            if dist[u] != float("inf") and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                parent[v] = u
                updated = True
        if not updated:
            break

    # V-th pass: any further relaxation implies a reachable negative cycle
    for u, v, w in edges:
        if dist[u] != float("inf") and dist[u] + w < dist[v]:
            return None, parent, True

    return dist, parent, False


def reconstruct_path(parent: List[Optional[int]], target: int) -> List[int]:
    """Rebuilds shortest path from source to target using parent pointers."""
    path: List[int] = []
    curr: Optional[int] = target
    while curr is not None:
        path.append(curr)
        curr = parent[curr]
    path.reverse()
    return path


def main() -> None:
    print("=" * 60)
    print("1. Bellman-Ford with Negative Edges (No Negative Cycle)")
    print("=" * 60)

    edges = [
        (0, 1, 6),
        (0, 2, 7),
        (1, 2, 8),
        (1, 3, 5),
        (1, 4, -4),
        (2, 3, -3),
        (2, 4, 9),
        (3, 1, -2),
        (4, 0, 2),
        (4, 3, 7),
    ]
    dist, parent, has_neg = bellman_ford(num_vertices=5, edges=edges, source=0)
    print(f"Negative cycle detected? : {has_neg}")
    if dist is not None:
        for node in range(5):
            path = reconstruct_path(parent, node)
            print(f"  0 -> {node}: dist = {int(dist[node]):>2} | path = {' -> '.join(map(str, path))}")

    print("\n" + "=" * 60)
    print("2. Bellman-Ford Detecting a Negative Weight Cycle")
    print("=" * 60)

    neg_cycle_edges = [
        (0, 1, 1),
        (1, 2, -3),
        (2, 0, 1),  # Cycle sum = 1 - 3 + 1 = -1
    ]
    dist2, _, has_neg2 = bellman_ford(num_vertices=3, edges=neg_cycle_edges, source=0)
    print("Edges:", neg_cycle_edges)
    print(f"Negative cycle detected? : {has_neg2}")
    print(f"Distances returned       : {dist2}")


if __name__ == "__main__":
    main()
