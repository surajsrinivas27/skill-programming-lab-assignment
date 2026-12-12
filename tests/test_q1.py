#!/usr/bin/env python3
"""
Tests for Substring Removal Game
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from q1_substring_removal_game import substring_removal_game


def test_basic():
    """Test basic cases."""
    assert substring_removal_game("111") == 3
    assert substring_removal_game("000") == 0
    assert substring_removal_game("101") == 1
    assert substring_removal_game("11011") == 2  # sequences: [2, 2], first takes 2
    print("Basic tests passed")


def test_multiple_sequences():
    """Test multiple sequences of 1s."""
    # sequences: [3, 2, 1] -> first takes 3 + 1 = 4
    assert substring_removal_game("11101101") == 4
    # sequences: [4, 3, 2] -> first takes 4 + 2 = 6
    assert substring_removal_game("11110111011") == 6
    print("Multiple sequence tests passed")


def test_edge_cases():
    """Test edge cases."""
    assert substring_removal_game("") == 0
    assert substring_removal_game("1") == 1
    assert substring_removal_game("0") == 0
    assert substring_removal_game("10") == 1
    assert substring_removal_game("01") == 1
    print("Edge case tests passed")


def test_alternating():
    """Test alternating 1s and 0s."""
    # sequences: [1, 1, 1, 1] sorted: [1, 1, 1, 1], first takes indices 0, 2 = 1+1 = 2
    assert substring_removal_game("1010101") == 2
    print("Alternating tests passed")


def test_large_input():
    """Test larger input."""
    s = "1" * 1000
    assert substring_removal_game(s) == 1000
    print("Large input test passed")


def run_all_tests():
    """Run all tests."""
    test_basic()
    test_multiple_sequences()
    test_edge_cases()
    test_alternating()
    test_large_input()
    print("\nAll Q1 tests passed!")


if __name__ == "__main__":
    run_all_tests()