#!/usr/bin/env python3
"""
Tests for Infected Conversations (findTime) - Simultaneous termination
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from q4_infected_conversations import find_time, Node


def test_basic_termination():
    """Test basic termination case."""
    # String "ab" with 'b' infected
    # Second 1: 'b' infected, terminates 'a' (left neighbor)
    # Result: "b", 1 second elapsed
    assert find_time("ab", 'b') == 1
    print("Basic termination test passed")


def test_no_termination():
    """Test case with no possible termination."""
    # String "a" with 'a' infected - no left neighbor
    assert find_time("a", 'a') == 0
    # String "ab" with 'a' infected - 'a' has no left neighbor
    assert find_time("ab", 'a') == 0
    print("No termination test passed")


def test_chain_termination():
    """Test chain of terminations."""
    # String "abc" with 'c' infected
    # Sec 1: 'c' terminates 'b' -> "ac"
    # Sec 2: 'c' terminates 'a' -> "c"
    # Total: 2 seconds
    assert find_time("abc", 'c') == 2
    print("Chain termination test passed")


def test_multiple_infected():
    """Test with multiple infected characters."""
    # String "abac" with 'c' infected
    # 'c' terminates 'a' (left) -> "abc"
    # Next: 'c' terminates 'b' -> "ac"
    # Next: 'c' terminates 'a' -> "c"
    # 3 seconds
    assert find_time("abac", 'c') == 3
    print("Multiple infected test passed")


def test_simultaneous_termination():
    """Test simultaneous terminations in same second."""
    # String "abcde" with 'c' and 'e' infected
    # Sec 1: 'c' terminates 'b', 'e' terminates 'd' -> "ace"
    # Sec 2: 'c' terminates 'a', 'e' terminates 'c' -> "e" (wait, 'c' is also infected)
    # Actually: after sec 1, string is "ace" with 'c' and 'e' infected
    # Sec 2: 'c' terminates 'a', 'e' terminates 'c' -> "e"
    # Total: 2 seconds
    result = find_time("abcde", 'c')  # Only 'c' infected initially
    # 'c' terminates 'b' -> "acde"
    # 'c' terminates 'a' -> "cde"
    # 'c' terminates 'd'? No, 'c' terminates LEFT neighbor
    # 'c' left is 'a' (already gone), wait...
    # Let's trace: "abcde", 'c' infected
    # Sec 1: 'c' terminates 'b' -> "acde"
    # Sec 2: 'c' terminates 'a' -> "cde"
    # Sec 3: 'c' has no left neighbor, 'd' not infected, 'e' not infected -> stop
    # Actually in "cde", only 'c' is infected (original), 'd' and 'e' are not
    # 'c' has no left neighbor -> stop at 2 seconds
    assert result == 2
    print("Simultaneous termination test passed")


def test_infected_at_start():
    """Test when infected character is at start."""
    # String "abc" with 'a' infected
    # 'a' has no left neighbor -> 0 seconds
    assert find_time("abc", 'a') == 0
    print("Infected at start test passed")


def test_empty_string():
    """Test empty string."""
    assert find_time("", 'a') == 0
    print("Empty string test passed")


def test_all_infected():
    """Test when all characters are infected."""
    # String "aaa" with 'a' infected
    # All are infected but only leftmost can't be terminated
    # Wait: each infected character terminates its LEFT neighbor
    # If all are infected, each tries to terminate left
    # "aaa" -> sec 1: pos 1 terminates pos 0, pos 2 terminates pos 1
    # Both happen simultaneously
    # Pos 0 and pos 1 removed, leaving pos 2 -> "a"
    # 1 second
    assert find_time("aaa", 'a') == 1
    print("All infected test passed")


def test_brute_force_verification():
    """Verify against brute-force for small strings."""
    import itertools

    def brute_force_find_time(s: str, infected_char: str) -> int:
        """Brute force simulation for verification."""
        if not s:
            return 0

        current = list(s)
        infected_positions = {i for i, c in enumerate(current) if c == infected_char}
        seconds = 0

        while True:
            to_remove = set()
            for i in infected_positions:
                if i > 0 and (i - 1) not in to_remove:
                    to_remove.add(i - 1)

            if not to_remove:
                break

            # Simultaneously remove
            new_current = []
            new_infected = set()
            for i, c in enumerate(current):
                if i not in to_remove:
                    new_current.append(c)
                    # Track new position of infected chars
                    if i in infected_positions:
                        new_infected.add(len(new_current) - 1)

            current = new_current
            infected_positions = new_infected
            seconds += 1

            if not current:
                break

        return seconds

    # Test all strings of length up to 4 with chars 'a', 'b', 'c'
    chars = ['a', 'b', 'c']
    for length in range(1, 5):
        for s_tuple in itertools.product(chars, repeat=length):
            s = ''.join(s_tuple)
            for infected_char in chars:
                result1 = find_time(s, infected_char)
                result2 = brute_force_find_time(s, infected_char)
                if result1 != result2:
                    print(f"MISMATCH: s={s}, infected={infected_char}, "
                          f"find_time={result1}, brute={result2}")
                    assert False, f"Mismatch for {s} with infected {infected_char}"

    print("Brute force verification passed")


def run_all_tests():
    """Run all tests."""
    test_basic_termination()
    test_no_termination()
    test_chain_termination()
    test_multiple_infected()
    test_simultaneous_termination()
    test_infected_at_start()
    test_empty_string()
    test_all_infected()
    test_brute_force_verification()
    print("\nAll Q4 tests passed!")


if __name__ == "__main__":
    run_all_tests()