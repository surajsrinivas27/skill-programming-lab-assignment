#!/usr/bin/env python3
"""
Integer to Roman Numeral Conversion

Problem: Convert an integer to its Roman numeral representation.

Standard Roman numerals:
I = 1, V = 5, X = 10, L = 50, C = 100, D = 500, M = 1000

Subtractive notation:
IV = 4, IX = 9, XL = 40, XC = 90, CD = 400, CM = 900

Note on Input Constraints:
The original reference report mentions values up to 1000 but does not
explicitly state the official input constraint range. The implementation
uses the standard Roman numeral range of 1-3999 (since 4000+ requires
overline notation not commonly used). This is documented as the
implementation's assumption, not as an officially verified constraint.

Time Complexity: O(1) - fixed number of iterations (max 15 for 3999)
Space Complexity: O(1) - fixed size output string
"""

import sys


def int_to_roman(num: int) -> str:
    """
    Convert an integer to Roman numeral.

    Args:
        num: Integer to convert (standard range 1-3999)

    Returns:
        Roman numeral string
    """
    # Define value-symbol pairs in descending order
    # Including subtractive combinations
    values = [
        (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
        (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
        (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'),
        (1, 'I')
    ]

    result = []
    for value, symbol in values:
        count = num // value
        if count > 0:
            result.append(symbol * count)
            num -= value * count
        if num == 0:
            break

    return ''.join(result)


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
            num = int(data[idx])
            idx += 1
            # Standard Roman numeral range assumption (1-3999)
            if num < 1 or num > 3999:
                results.append("Invalid input (range 1-3999)")
            else:
                results.append(int_to_roman(num))

    sys.stdout.write('\n'.join(results))


if __name__ == "__main__":
    solve()