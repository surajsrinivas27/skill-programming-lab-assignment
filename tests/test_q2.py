#!/usr/bin/env python3
"""
Tests for Robot Power Equalization (Minimize sum of absolute deviations from median)
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from q2_robot_power_equalization import min_operations_to_equalize


def test_official_samples():
    """Test the official sample cases."""
    # Sample 1: 5 robots [1,2,3,4,5], median=3, sum=|1-3|+|2-3|+|3-3|+|4-3|+|5-3|=2+1+0+1+2=6
    assert min_operations_to_equalize([1, 2, 3, 4, 5]) == 6

    # Sample 2: 10 robots [10,20,30,40,50,51,52,53,54,55]
    # Sorted: [10,20,30,40,50,51,52,53,54,55]
    # Median index = 10//2 = 5, median = 51
    # Sum = 41+31+21+11+1+0+1+2+3+4 = 115
    assert min_operations_to_equalize([10, 20, 30, 40, 50, 51, 52, 53, 54, 55]) == 115
    print("Official samples passed")


def test_basic():
    """Test basic cases."""
    # Single robot - no operations needed
    assert min_operations_to_equalize([5]) == 0
    # Two robots - median is either
    assert min_operations_to_equalize([1, 3]) == 2
    # Three robots - median is middle
    assert min_operations_to_equalize([1, 2, 3]) == 2
    print("Basic tests passed")


def test_odd_count():
    """Test odd number of robots."""
    assert min_operations_to_equalize([1, 2, 5, 8, 9]) == 14
    assert min_operations_to_equalize([10, 20, 30]) == 20
    print("Odd count tests passed")


def test_even_count():
    """Test even number of robots."""
    assert min_operations_to_equalize([1, 2, 3, 4]) == 4
    assert min_operations_to_equalize([5, 10]) == 5
    print("Even count tests passed")


def test_duplicates():
    """Test with duplicate values."""
    assert min_operations_to_equalize([5, 5, 5]) == 0
    assert min_operations_to_equalize([1, 1, 2, 2]) == 2
    print("Duplicate tests passed")


def test_negative_values():
    """Test with negative values."""
    assert min_operations_to_equalize([-2, -1, 0, 1, 2]) == 6
    print("Negative value tests passed")


def test_large_input():
    """Test larger input."""
    powers = list(range(1, 101))
    expected = sum(abs(x - 50) for x in powers)
    assert min_operations_to_equalize(powers) == expected
    print("Large input test passed")


def run_all_tests():
    """Run all tests."""
    test_official_samples()
    test_basic()
    test_odd_count()
    test_even_count()
    test_duplicates()
    test_negative_values()
    test_large_input()
    print("\nAll Q2 tests passed!")


if __name__ == "__main__":
    run_all_tests()