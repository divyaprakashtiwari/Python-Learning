"""
Example 01: Dijkstra's Algorithm using a Min-Heap (Priority Queue)

Demonstrates:
1. Lazy deletion pattern in Python's heapq (skipping stale heap entries).
2. Single-source shortest paths for graphs with non-negative edge weights.
3. Full shortest path reconstruction via predecessor map.
4. Early exit optimization when querying a single target destination.

Time Complexity: O((V + E) log V)
Space Complexity: O(V + E)
"""

import heapq
from typing import Dict, List, Optional, Tuple


def dijkstra(
    num_nodes: int,
    adj: Dict[int, List[Tuple[int, int]]],
    source: int,
    target: Optional[int] = None,
) -> Tuple[List[float], List[Optional[int]]]:
    """Computes shortest distances from source using non-negative edge weights."""
    dist: List[float] = [float("inf")] * num_nodes
    parent: List[Optional[int]] = [None] * num_nodes
    dist[source] = 0

    # Min-heap holds (distance, node)
    heap: List[Tuple[float, int]] = [(0, source)]

    while heap:
        d, u = heapq.heappop(heap)

        # Lazy deletion: skip outdated entries whose distance is already beaten
        if d > dist[u]:
            continue

        # Optional early exit when the target vertex is popped with final distance
        if target is not None and u == target:
            break

        for v, weight in adj.get(u, []):
            if weight < 0:
                raise ValueError("Dijkstra's algorithm requires non-negative edge weights.")
            new_dist = d + weight
            if new_dist < dist[v]:
                dist[v] = new_dist
                parent[v] = u
                heapq.heappush(heap, (new_dist, v))

    return dist, parent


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
    print("1. Dijkstra's Algorithm (Single-Source Shortest Paths)")
    print("=" * 60)

    adj: Dict[int, List[Tuple[int, int]]] = {
        0: [(1, 4), (2, 1)],
        1: [(3, 1)],
        2: [(1, 2), (3, 5)],
        3: [(4, 3)],
        4: [(5, 2)],
        5: [],
    }
    dist, parent = dijkstra(num_nodes=6, adj=adj, source=0)

    print("Shortest paths from node 0:")
    for node in range(6):
        path = reconstruct_path(parent, node)
        print(f"  0 -> {node}: dist = {int(dist[node]):>2} | path = {' -> '.join(map(str, path))}")

    print("\n" + "=" * 60)
    print("2. Early-Exit Point-to-Point Query (0 -> 4)")
    print("=" * 60)

    dist_t, parent_t = dijkstra(num_nodes=6, adj=adj, source=0, target=4)
    path_t = reconstruct_path(parent_t, 4)
    print(f"  Shortest 0 -> 4: dist = {int(dist_t[4])} | path = {' -> '.join(map(str, path_t))}")


if __name__ == "__main__":
    main()
