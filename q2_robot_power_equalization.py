#!/usr/bin/env python3
"""
Robot Power Equalization

Problem:
Given power levels of n robots, find a target power level such that
the sum of absolute differences from this target is minimized.
The optimal target is the median of the power levels.

Input: Number of test cases, each with n followed by n integers
Output: Minimum sum of absolute deviations from median for each test case

Approach:
- Sort the array of power levels
- The median minimizes the sum of absolute deviations
- For odd n: median is the middle element
- For even n: any value between the two middle elements works;
  we can use either middle element
- Calculate sum of |power[i] - median| for all i

Time Complexity: O(n log n) per test case for sorting
Space Complexity: O(n) for storing the array
"""

import sys


def min_operations_to_equalize(powers: list) -> int:
    """
    Calculate minimum sum of absolute differences from median.

    Args:
        powers: List of integers representing robot power levels

    Returns:
        Minimum sum of absolute deviations
    """
    n = len(powers)
    if n == 0:
        return 0

    # Sort to find median
    powers.sort()

    # Median minimizes sum of absolute deviations
    median = powers[n // 2]

    # Sum of absolute differences from median
    total = sum(abs(p - median) for p in powers)

    return total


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
            powers = list(map(int, data[idx:idx + n]))
            idx += n
            results.append(str(min_operations_to_equalize(powers)))

    sys.stdout.write('\n'.join(results))


if __name__ == "__main__":
    solve()