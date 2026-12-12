#!/usr/bin/env python3
"""
Non-Overlapping File Transfers

Problem: Given file transfer intervals, find the maximum number of
non-overlapping transfers that can be scheduled.

Approach:
- Classic interval scheduling (greedy algorithm)
- Sort intervals by end time
- Greedily select the earliest finishing interval that doesn't overlap
- This gives the maximum number of non-overlapping intervals

Note: The input format includes a second value per interval that needs
investigation. Based on typical problems, this might be:
- Transfer size/weight (for weighted interval scheduling)
- Priority
- Or it might be irrelevant

For now, I'll implement the standard unweighted version assuming the
second value is the end time and the first is the start time.

Time Complexity: O(n log n) for sorting
Space Complexity: O(n) for storing intervals
"""

import sys


def max_non_overlapping_transfers(intervals: list) -> int:
    """
    Find maximum number of non-overlapping file transfers.

    Args:
        intervals: List of (start, end) tuples representing transfer intervals

    Returns:
        Maximum number of non-overlapping transfers
    """
    if not intervals:
        return 0

    # Sort by end time
    intervals.sort(key=lambda x: x[1])

    count = 0
    last_end = -1

    for start, end in intervals:
        if start >= last_end:
            count += 1
            last_end = end

    return count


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
                    # Read two values per interval
                    # First is start, second is end (investigating the second value)
                    start = int(data[idx])
                    end = int(data[idx + 1])
                    idx += 2
                    intervals.append((start, end))
            results.append(str(max_non_overlapping_transfers(intervals)))

    sys.stdout.write('\n'.join(results))


if __name__ == "__main__":
    solve()