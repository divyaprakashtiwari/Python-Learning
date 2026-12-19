"""
Example 03: Dijkstra on a 2D Grid - Path With Minimum Effort (LeetCode 1631)

Demonstrates:
1. Treating a 2D matrix as an implicit weighted graph where edge weights are
   computed on the fly as abs(height[nr][nc] - height[r][c]).
2. Minimax path relaxation: path cost is max(effort_so_far, step_diff) rather
   than the sum of edge weights.
3. Also compares with standard minimum-sum weighted grid shortest path.

Time Complexity: O(R * C * log(R * C))
Space Complexity: O(R * C)
"""

import heapq
from typing import List, Tuple


def minimum_effort_path(heights: List[List[int]]) -> int:
    """LeetCode 1631: Returns minimum max height difference from top-left to bottom-right."""
    rows, cols = len(heights), len(heights[0])
    effort = [[float("inf")] * cols for _ in range(rows)]
    effort[0][0] = 0

    # Min-heap holds (current_max_effort, row, col)
    heap: List[Tuple[int, int, int]] = [(0, 0, 0)]
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while heap:
        curr_eff, r, c = heapq.heappop(heap)
        if curr_eff > effort[r][c]:
            continue
        if r == rows - 1 and c == cols - 1:
            return curr_eff

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                step = abs(heights[nr][nc] - heights[r][c])
                next_eff = max(curr_eff, step)
                if next_eff < effort[nr][nc]:
                    effort[nr][nc] = next_eff
                    heapq.heappush(heap, (next_eff, nr, nc))

    return 0


def min_cost_weighted_grid(grid: List[List[int]]) -> int:
    """Standard 4-directional minimum sum path using Dijkstra (non-negative cells)."""
    rows, cols = len(grid), len(grid[0])
    dist = [[float("inf")] * cols for _ in range(rows)]
    dist[0][0] = grid[0][0]
    heap: List[Tuple[int, int, int]] = [(grid[0][0], 0, 0)]
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while heap:
        cost, r, c = heapq.heappop(heap)
        if cost > dist[r][c]:
            continue
        if r == rows - 1 and c == cols - 1:
            return cost
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                new_cost = cost + grid[nr][nc]
                if new_cost < dist[nr][nc]:
                    dist[nr][nc] = new_cost
                    heapq.heappush(heap, (new_cost, nr, nc))

    return int(dist[rows - 1][cols - 1])


def main() -> None:
    print("=" * 60)
    print("1. Path With Minimum Effort (LeetCode 1631)")
    print("=" * 60)

    heights1 = [
        [1, 2, 2],
        [3, 8, 2],
        [5, 3, 5],
    ]
    print("Heights Grid 1:")
    for row in heights1:
        print(" ", row)
    print("Minimum Effort Path Cost:", minimum_effort_path(heights1))

    heights2 = [
        [1, 2, 1, 1, 1],
        [1, 2, 1, 2, 1],
        [1, 2, 1, 2, 1],
        [1, 2, 1, 2, 1],
        [1, 1, 1, 2, 1],
    ]
    print("\nHeights Grid 2 (snake path has effort 0):")
    print("Minimum Effort Path Cost:", minimum_effort_path(heights2))

    print("\n" + "=" * 60)
    print("2. 4-Directional Minimum Sum Path in Weighted Grid")
    print("=" * 60)

    weights = [
        [1, 3, 1],
        [1, 5, 1],
        [4, 2, 1],
    ]
    print("Weights Grid:")
    for row in weights:
        print(" ", row)
    print("Minimum Sum Path Cost   :", min_cost_weighted_grid(weights))


if __name__ == "__main__":
    main()
