"""
Example 02: Prim's Algorithm for Minimum Spanning Tree (with Min-Heap)

Demonstrates:
1. Growing the MST outward from an arbitrary starting vertex.
2. Selecting the minimum-weight edge crossing the cut between visited and unvisited sets.
3. Tracking parent pointers to output the exact MST edges.

Time Complexity: O((V + E) log V)
Space Complexity: O(V + E)
"""

import heapq
from typing import Dict, List, Optional, Tuple


def prim_mst(
    num_vertices: int,
    adj: Dict[int, List[Tuple[int, int]]],
    start: int = 0,
) -> Tuple[int, List[Tuple[int, int, int]], bool]:
    """Computes MST using Prim's greedy cut-expansion algorithm with a min-heap."""
    visited = set()
    # Min-heap holds (edge_weight, current_node, parent_node)
    min_heap: List[Tuple[int, int, Optional[int]]] = [(0, start, None)]
    mst_edges: List[Tuple[int, int, int]] = []
    total_weight = 0

    while min_heap and len(visited) < num_vertices:
        weight, u, parent = heapq.heappop(min_heap)
        if u in visited:
            continue

        visited.add(u)
        total_weight += weight
        if parent is not None:
            mst_edges.append((parent, u, weight))

        for v, w in adj.get(u, []):
            if v not in visited:
                heapq.heappush(min_heap, (w, v, u))

    is_connected = len(visited) == num_vertices
    return total_weight, mst_edges, is_connected


def build_undirected_adj(
    num_vertices: int, edges: List[Tuple[int, int, int]]
) -> Dict[int, List[Tuple[int, int]]]:
    adj: Dict[int, List[Tuple[int, int]]] = {i: [] for i in range(num_vertices)}
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    return adj


def main() -> None:
    print("=" * 60)
    print("1. Prim's MST Starting from Vertex 0")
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
    adj = build_undirected_adj(6, edges)
    total, mst, connected = prim_mst(num_vertices=6, adj=adj, start=0)

    print(f"Connected?   : {connected}")
    print(f"Total Weight : {total}")
    print("MST Edges    :")
    for u, v, w in mst:
        print(f"  {u} -- {v} (weight {w})")

    print("\n" + "=" * 60)
    print("2. Starting from a Different Root Yields Same Total MST Weight")
    print("=" * 60)

    total_from_4, mst_from_4, _ = prim_mst(num_vertices=6, adj=adj, start=4)
    print(f"Start = 4 -> Total Weight: {total_from_4} | Edges: {mst_from_4}")


if __name__ == "__main__":
    main()
