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

Correct Mathematical Reasoning:
- Let V be the total number of vowels in the string.
- If V == 0: Alex has no valid move (cannot remove substring with odd vowel count).
  Chris wins immediately.
- If V is odd: Alex can remove the ENTIRE string in one move (odd vowel count).
  Alex wins immediately.
- If V is even and V > 0:
  - Alex removes a substring containing EXACTLY ONE vowel (odd=1).
  - Remaining vowel count = V - 1, which is ODD.
  - Chris must remove a substring with EVEN vowel count.
  - After Chris's move, remaining vowel count stays ODD (odd - even = odd).
  - Alex can then remove the ENTIRE remaining string (odd vowel count).
  - Alex wins.

Key insight: Alex wins if and only if V > 0 (string contains at least one vowel).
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