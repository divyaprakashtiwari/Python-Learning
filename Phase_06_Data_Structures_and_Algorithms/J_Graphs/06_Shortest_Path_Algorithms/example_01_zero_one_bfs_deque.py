"""
Example 01: 0-1 BFS using a Double-Ended Queue (Deque)

Demonstrates:
1. Finding shortest paths in graphs with edge weights restricted to {0, 1}.
   - Weight 0 edge -> push neighbor to the FRONT of the deque.
   - Weight 1 edge -> push neighbor to the BACK of the deque.
2. Grid problem application: Minimum Cost to Make at Least One Valid Path
   (LeetCode 1368 style).

Time Complexity: O(V + E) -- strictly faster than Dijkstra's O((V + E) log V)!
Space Complexity: O(V)
"""

from collections import deque
from typing import Dict, List, Tuple


def zero_one_bfs(
    num_nodes: int, adj: Dict[int, List[Tuple[int, int]]], start: int
) -> List[float]:
    """Computes shortest distances from start when all edge weights are 0 or 1."""
    dist: List[float] = [float("inf")] * num_nodes
    dist[start] = 0
    dq: deque[int] = deque([start])

    while dq:
        u = dq.popleft()
        for v, weight in adj.get(u, []):
            if weight not in (0, 1):
                raise ValueError(f"0-1 BFS only supports weights 0 or 1, got {weight}.")
            if dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                if weight == 0:
                    dq.appendleft(v)
                else:
                    dq.append(v)

    return dist


def min_cost_valid_path(grid: List[List[int]]) -> int:
    """LeetCode 1368: Grid arrows 1=R, 2=L, 3=D, 4=U.

    Following the arrow costs 0; changing it costs 1.
    Returns minimum cost from (0, 0) to (rows - 1, cols - 1).
    """
    rows, cols = len(grid), len(grid[0])
    # Map direction code to (dr, dc)
    directions = {1: (0, 1), 2: (0, -1), 3: (1, 0), 4: (-1, 0)}

    dist = [[float("inf")] * cols for _ in range(rows)]
    dist[0][0] = 0
    dq: deque[Tuple[int, int]] = deque([(0, 0)])

    while dq:
        r, c = dq.popleft()
        for code, (dr, dc) in directions.items():
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                cost = 0 if grid[r][c] == code else 1
                if dist[r][c] + cost < dist[nr][nc]:
                    dist[nr][nc] = dist[r][c] + cost
                    if cost == 0:
                        dq.appendleft((nr, nc))
                    else:
                        dq.append((nr, nc))

    return int(dist[rows - 1][cols - 1])


def main() -> None:
    print("=" * 60)
    print("1. 0-1 BFS on Weighted Graph (Weights in {0, 1})")
    print("=" * 60)

    adj: Dict[int, List[Tuple[int, int]]] = {
        0: [(1, 0), (2, 1)],
        1: [(2, 1), (3, 1)],
        2: [(3, 0), (4, 1)],
        3: [(4, 0)],
        4: [],
    }
    distances = zero_one_bfs(5, adj, start=0)
    print("Shortest distances from node 0:")
    for node, d in enumerate(distances):
        print(f"  0 -> {node}: cost {int(d)}")

    print("\n" + "=" * 60)
    print("2. Minimum Cost to Make at Least One Valid Path (Grid)")
    print("=" * 60)

    grid = [
        [1, 1, 1, 1],
        [2, 2, 2, 2],
        [1, 1, 1, 1],
        [2, 2, 2, 2],
    ]
    print("Grid:")
    for row in grid:
        print(" ", row)
    print("Minimum arrow changes needed:", min_cost_valid_path(grid))


if __name__ == "__main__":
    main()
