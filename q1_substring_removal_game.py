#!/usr/bin/env python3
"""
Substring Removal Game (Vowel-based)

Problem:
Two players, Alex and Chris, play a game on a string.
- Alex can remove any substring containing an ODD number of vowels.
- Chris can remove any substring containing an EVEN number of vowels.
- Players alternate turns starting with Alex.
- The last player able to make a valid move wins.
- Alex wins if and only if the string contains at least one vowel.

Input: Number of test cases followed by strings (one per test case)
Output: "Alex" or "Chris" for each test case

Approach:
- If the string has no vowels, Alex cannot make a move -> Chris wins
- If the string has at least one vowel, Alex can always win by removing
  a single vowel (substring of length 1 with odd=1 vowel)
  This leaves an even number of vowels for Chris, and the game reduces
  to a state where Alex can always respond to maintain winning position.

Key insight: Alex wins iff there is at least one vowel in the string.
Vowels are: a, e, i, o, u (both lowercase and uppercase)

Time Complexity: O(n) per test case where n is string length
Space Complexity: O(1)
"""

import sys


VOWELS = set('aeiouAEIOU')


def has_vowel(s: str) -> bool:
    """Check if string contains at least one vowel."""
    return any(c in VOWELS for c in s)


def substring_removal_game(s: str) -> str:
    """
    Determine winner of the vowel-based substring removal game.

    Args:
        s: Input string

    Returns:
        "Alex" if Alex wins, "Chris" otherwise
    """
    # Alex wins if and only if the string contains at least one vowel
    return "Alex" if has_vowel(s) else "Chris"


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
            results.append(substring_removal_game(s))

    sys.stdout.write('\n'.join(results))


if __name__ == "__main__":
    solve()