#!/usr/bin/env python3
"""
Non-Overlapping File Transfers (Minimum Schedules)

Problem:
Given file transfer intervals, determine the minimum number of schedules
required such that no two transfers in the same schedule conflict.

Two transfers conflict if their intervals overlap OR are within one unit
of separation. That is, interval [a, b] conflicts with [c, d] if they
are not separated by at least 2 units (b + 1 < c or d + 1 < a).

The reference implementation models each interval [a, b] as an effective
interval [a, b+1] and uses a sweep-line approach to find the maximum
number of simultaneous effective intervals.

Input format (from reference):
- t test cases
- For each test case: n (number of intervals)
- n lines each with two integers: start and end of interval

Output: Minimum number of schedules (maximum overlap count) for each test case

Approach:
- Convert each interval [start, end] to effective interval [start, end + 1]
- Create events: (start, +1) and (end + 2, -1) for sweep line
- Sort events by position, then by type (end before start at same position)
- Sweep through events, tracking current overlap
- Maximum overlap = minimum number of schedules needed

Time Complexity: O(n log n) per test case for sorting events
Space Complexity: O(n) for events
"""

import sys


def min_schedules(intervals: list) -> int:
    """
    Calculate minimum number of schedules needed.

    Args:
        intervals: List of (start, end) tuples representing transfer intervals

    Returns:
        Minimum number of schedules (maximum simultaneous effective intervals)
    """
    if not intervals:
        return 0

    events = []
    for start, end in intervals:
        # Effective interval is [start, end + 1]
        # Event at start: +1 (interval begins)
        # Event at end + 2: -1 (interval ends, since end+1 is last occupied)
        events.append((start, 1))
        events.append((end + 2, -1))

    # Sort by position, then by delta (-1 before +1 at same position)
    events.sort(key=lambda x: (x[0], x[1]))

    current = 0
    max_overlap = 0

    for _, delta in events:
        current += delta
        max_overlap = max(max_overlap, current)

    return max_overlap


def solve():
    """Read input from stdin and output the result."""
    data = sys.stdin.read().strip().split()
    if not data:
        return

    t = int(data[0])
    idx = 1
    results = []

    for _ in range(t):
        if idx < len(data):
            n = int(data[idx])
            idx += 1
            intervals = []
            for _ in range(n):
                if idx + 1 < len(data):
                    start = int(data[idx])
                    end = int(data[idx + 1])
                    idx += 2
                    intervals.append((start, end))
            results.append(str(min_schedules(intervals)))

    sys.stdout.write('\n'.join(results))


if __name__ == "__main__":
    solve()