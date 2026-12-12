#!/usr/bin/env python3
"""
Robot Power Equalization

Problem: Given the power levels of n robots, we can perform operations where
we choose two robots and transfer 1 unit of power from one to the other.
Find the minimum number of operations to make all robots have equal power,
or determine if it's impossible.

Approach:
- For equalization to be possible, the total power must be divisible by n
- If possible, target power per robot = total // n
- Minimum operations = sum of positive differences from target (or negative)
- Each operation transfers 1 unit, so we count how many units need to move

Time Complexity: O(n) for single pass through the array
Space Complexity: O(1) excluding input storage
"""

import sys


def robot_power_equalization(powers: list) -> int:
    """
    Calculate minimum operations to equalize robot powers.

    Args:
        powers: List of integers representing robot power levels

    Returns:
        Minimum number of operations, or -1 if impossible
    """
    n = len(powers)
    total = sum(powers)

    # Check if equalization is possible
    if total % n != 0:
        return -1

    target = total // n

    # Count operations needed (sum of positive differences)
    operations = 0
    for power in powers:
        if power > target:
            operations += power - target

    return operations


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
            results.append(str(robot_power_equalization(powers)))

    sys.stdout.write('\n'.join(results))


if __name__ == "__main__":
    solve()