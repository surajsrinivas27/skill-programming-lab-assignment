#!/usr/bin/env python3
"""
Substring Removal Game

Problem: Given a binary string, two players take turns removing a substring
consisting of only '1's. The score is the length of the removed substring.
Find the maximum score the first player can achieve if both play optimally.

Approach:
- The optimal strategy is to take the longest contiguous sequences of '1's
- Player 1 will take the longest, then player 2 takes the next longest, etc.
- Sum up the lengths of sequences at even indices (0, 2, 4, ...) after sorting descending

Time Complexity: O(n log n) due to sorting, where n is the number of '1' sequences
Space Complexity: O(n) for storing the sequence lengths
"""

import sys


def substring_removal_game(s: str) -> int:
    """
    Calculate the maximum score the first player can achieve in the
    substring removal game.

    Args:
        s: Binary string consisting of '0's and '1's

    Returns:
        Maximum score first player can achieve with optimal play
    """
    # Find all contiguous sequences of '1's
    sequences = []
    count = 0

    for char in s:
        if char == '1':
            count += 1
        else:
            if count > 0:
                sequences.append(count)
                count = 0

    # Don't forget the last sequence if string ends with '1'
    if count > 0:
        sequences.append(count)

    # Sort sequences in descending order
    sequences.sort(reverse=True)

    # First player takes sequences at even indices (0, 2, 4, ...)
    first_player_score = sum(sequences[i] for i in range(0, len(sequences), 2))

    return first_player_score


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
            s = data[idx]
            idx += 1
            results.append(str(substring_removal_game(s)))

    sys.stdout.write('\n'.join(results))


if __name__ == "__main__":
    solve()