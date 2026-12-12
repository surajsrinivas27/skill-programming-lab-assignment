#!/usr/bin/env python3
"""
Tests for Non-Overlapping File Transfers
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from q3_file_transfers import max_non_overlapping_transfers


def test_basic():
    """Test basic cases."""
    # No intervals
    assert max_non_overlapping_transfers([]) == 0
    # Single interval
    assert max_non_overlapping_transfers([(1, 2)]) == 1
    print("Basic tests passed")


def test_non_overlapping():
    """Test clearly non-overlapping intervals."""
    # (1,2), (3,4), (5,6) - all non-overlapping
    intervals = [(1, 2), (3, 4), (5, 6)]
    assert max_non_overlapping_transfers(intervals) == 3
    print("Non-overlapping tests passed")


def test_overlapping():
    """Test overlapping intervals."""
    # (1,4), (2,3), (3,5) - optimal is (2,3) + (3,5) = 2
    intervals = [(1, 4), (2, 3), (3, 5)]
    assert max_non_overlapping_transfers(intervals) == 2
    print("Overlapping tests passed")


def test_shared_endpoints():
    """Test intervals sharing endpoints."""
    # (1,2), (2,3), (3,4) - can all be taken (end == start is OK)
    intervals = [(1, 2), (2, 3), (3, 4)]
    assert max_non_overlapping_transfers(intervals) == 3
    print("Shared endpoints tests passed")


def test_complex():
    """Test more complex cases."""
    # Classic interval scheduling example
    intervals = [(1, 3), (2, 4), (3, 5), (0, 6), (5, 7), (8, 9)]
    # Sorted by end: (1,3), (2,4), (3,5), (0,6), (5,7), (8,9)
    # Greedy: (1,3), (3,5), (5,7), (8,9) = 4
    assert max_non_overlapping_transfers(intervals) == 4
    print("Complex tests passed")


def test_unsorted_input():
    """Test that input order doesn't matter."""
    intervals1 = [(5, 7), (1, 3), (8, 9), (3, 5), (0, 6), (2, 4)]
    intervals2 = [(1, 3), (2, 4), (3, 5), (0, 6), (5, 7), (8, 9)]
    assert max_non_overlapping_transfers(intervals1) == max_non_overlapping_transfers(intervals2)
    print("Unsorted input tests passed")


def run_all_tests():
    """Run all tests."""
    test_basic()
    test_non_overlapping()
    test_overlapping()
    test_shared_endpoints()
    test_complex()
    test_unsorted_input()
    print("\nAll Q3 tests passed!")


if __name__ == "__main__":
    run_all_tests()