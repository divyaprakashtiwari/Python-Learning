"""
Example 03: Course Schedule I & II (LeetCode 207 & 210) and Alien Dictionary Check

Demonstrates:
1. Course Schedule I (LeetCode 207): Check whether all courses can be finished.
2. Course Schedule II (LeetCode 210): Return a valid ordering of courses to take.
3. Practical build/task ordering with human-readable labels.

Time Complexity: O(V + E)
Space Complexity: O(V + E)
"""

from collections import deque
from typing import Dict, List


def can_finish_courses(num_courses: int, prerequisites: List[List[int]]) -> bool:
    """LeetCode 207: Determines if all courses can be completed."""
    return len(find_course_order(num_courses, prerequisites)) == num_courses


def find_course_order(num_courses: int, prerequisites: List[List[int]]) -> List[int]:
    """LeetCode 210: Returns a valid course order, or [] if impossible.

    Each pair [course, prereq] means prereq -> course.
    """
    adj: List[List[int]] = [[] for _ in range(num_courses)]
    indegree: List[int] = [0] * num_courses

    for course, prereq in prerequisites:
        adj[prereq].append(course)
        indegree[course] += 1

    queue: deque[int] = deque(c for c in range(num_courses) if indegree[c] == 0)
    order: List[int] = []

    while queue:
        curr = queue.popleft()
        order.append(curr)
        for nxt in adj[curr]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)

    return order if len(order) == num_courses else []


def resolve_task_order(tasks: List[str], dependencies: List[tuple[str, str]]) -> List[str]:
    """Orders named tasks where each (before, after) means 'before' runs first."""
    adj: Dict[str, List[str]] = {task: [] for task in tasks}
    indegree: Dict[str, int] = {task: 0 for task in tasks}

    for before, after in dependencies:
        adj[before].append(after)
        indegree[after] += 1

    queue: deque[str] = deque(sorted(t for t in tasks if indegree[t] == 0))
    order: List[str] = []

    while queue:
        t = queue.popleft()
        order.append(t)
        for nxt in adj[t]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)

    if len(order) != len(tasks):
        raise ValueError("Circular dependency detected among tasks.")
    return order


def main() -> None:
    print("=" * 60)
    print("1. Course Schedule I & II (Valid DAG)")
    print("=" * 60)

    num_courses = 4
    prereqs = [[1, 0], [2, 0], [3, 1], [3, 2]]
    print(f"Courses: {num_courses}, Prerequisites: {prereqs}")
    print(f"Can finish all courses? : {can_finish_courses(num_courses, prereqs)}")
    print(f"Valid course order      : {find_course_order(num_courses, prereqs)}")

    print("\n" + "=" * 60)
    print("2. Course Schedule with Circular Dependency")
    print("=" * 60)

    cyclic_prereqs = [[1, 0], [0, 1]]
    print(f"Courses: 2, Prerequisites: {cyclic_prereqs}")
    print(f"Can finish all courses? : {can_finish_courses(2, cyclic_prereqs)}")
    print(f"Valid course order      : {find_course_order(2, cyclic_prereqs)}")

    print("\n" + "=" * 60)
    print("3. Software Build Pipeline Dependency Resolution")
    print("=" * 60)

    tasks = ["compile", "lint", "test", "package", "deploy"]
    deps = [
        ("lint", "compile"),
        ("compile", "test"),
        ("test", "package"),
        ("package", "deploy"),
    ]
    print("Build Order:", " -> ".join(resolve_task_order(tasks, deps)))


if __name__ == "__main__":
    main()
