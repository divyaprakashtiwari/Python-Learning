"""
Example 02: Network Delay Time (LC 743) & Cheapest Flights Within K Stops (LC 787)

Demonstrates:
1. Network Delay Time (LeetCode 743): Standard Dijkstra returning max distance.
2. Cheapest Flights Within K Stops (LeetCode 787): Modified state-space Dijkstra
   tracking (cost, city, stops_used) and pruning worse stop counts.

Time Complexity:
- Network Delay Time: O((V + E) log V)
- Cheapest Flights: O(E * K log(V * K)) in worst case
Space Complexity: O(V + E)
"""

import heapq
from typing import Dict, List, Tuple


def network_delay_time(times: List[List[int]], n: int, k: int) -> int:
    """LeetCode 743: Returns time for all n nodes (1..n) to receive a signal from k."""
    adj: Dict[int, List[Tuple[int, int]]] = {i: [] for i in range(1, n + 1)}
    for u, v, w in times:
        adj[u].append((v, w))

    dist: Dict[int, float] = {i: float("inf") for i in range(1, n + 1)}
    dist[k] = 0
    heap: List[Tuple[float, int]] = [(0, k)]

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(heap, (d + w, v))

    max_time = max(dist.values())
    return -1 if max_time == float("inf") else int(max_time)


def find_cheapest_price(
    n: int, flights: List[List[int]], src: int, dst: int, k: int
) -> int:
    """LeetCode 787: Cheapest flight from src to dst using at most k stops."""
    adj: Dict[int, List[Tuple[int, int]]] = {i: [] for i in range(n)}
    for u, v, price in flights:
        adj[u].append((v, price))

    # Track the fewest stops seen so far when reaching a node with a popped cost
    best_stops: List[float] = [float("inf")] * n
    # Min-heap holds (total_cost, node, stops_taken)
    heap: List[Tuple[int, int, int]] = [(0, src, 0)]

    while heap:
        cost, u, stops = heapq.heappop(heap)
        if u == dst:
            return cost
        if stops > k or stops >= best_stops[u]:
            continue

        best_stops[u] = stops
        for v, price in adj[u]:
            heapq.heappush(heap, (cost + price, v, stops + 1))

    return -1


def main() -> None:
    print("=" * 60)
    print("1. Network Delay Time (LeetCode 743)")
    print("=" * 60)

    times = [[2, 1, 1], [2, 3, 1], [3, 4, 1]]
    print(f"Edges: {times}, n=4, start=2")
    print(f"Time for all nodes to receive signal: {network_delay_time(times, 4, 2)}")

    disconnected = [[1, 2, 1]]
    print(f"Edges: {disconnected}, n=3, start=1 -> Result: {network_delay_time(disconnected, 3, 1)}")

    print("\n" + "=" * 60)
    print("2. Cheapest Flights Within K Stops (LeetCode 787)")
    print("=" * 60)

    flights = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
    print(f"Flights: {flights}")
    print(f"Cheapest 0 -> 3 with at most 1 stop: {find_cheapest_price(4, flights, 0, 3, 1)}")
    print(f"Cheapest 0 -> 3 with at most 0 stop: {find_cheapest_price(4, flights, 0, 3, 0)}")


if __name__ == "__main__":
    main()
