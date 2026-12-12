#!/usr/bin/env python3
"""
Non-Overlapping File Transfers (Minimum Schedules with Separation)

Problem:
Given file transfer intervals, determine the minimum number of schedules
required such that no two transfers in the same schedule conflict.

Two transfers conflict if their intervals overlap OR are within one unit
of separation. That is, interval [a, b] conflicts with [c, d] if they
are not separated by at least 2 units (b + 1 < c or d + 1 < a).

The reference implementation models each interval [a, b] as an effective
interval [a, b+1] and uses a sweep-line approach to find the maximum
number of simultaneous effective intervals.

Input Format (from reference implementation):
- First integer: n (number of intervals)
- Second integer: UNKNOWN standalone parameter (meaning not established by report)
- Next 2*n integers: n interval pairs (start, end)
- NO test case count

The meaning of the second integer (standalone parameter after n) is not
documented in the available reference report. It is preserved in the
parsing logic exactly as the reference implementation uses it.

Original sample 1:
Input:
3
2
1 4
2 5
7 8
Expected output: 2

Original sample 2:
Input:
3
2
1 2
3 4
6 7
Expected output: 2

Approach:
- Convert each interval [start, end] to effective interval [start, end + 1]
- Create events: (start, +1) and (end + 2, -1) for sweep line
- Sort events by position, then by type (end before start at same position)
- Sweep through events, tracking current overlap
- Maximum overlap = minimum number of schedules needed

Time Complexity: O(n log n) for sorting events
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

    # Reference implementation parsing pattern:
    # n = int(data[0])
    # vals = list(map(int, data[2:2 + 2*n]))
    # This skips data[1] (one standalone value)

    n = int(data[0])
    if len(data) < 2 + 2 * n:
        return

    # Skip the standalone parameter at data[1]
    # Read n interval pairs starting from data[2]
    intervals = []
    for i in range(n):
        start = int(data[2 + 2 * i])
        end = int(data[2 + 2 * i + 1])
        intervals.append((start, end))

    result = min_schedules(intervals)
    sys.stdout.write(str(result))


if __name__ == "__main__":
    solve()