#!/usr/bin/env python3
"""
Tests for Robot Power Equalization (Minimize sum of absolute deviations from median)
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from q2_robot_power_equalization import min_operations_to_equalize


def test_basic():
    """Test basic cases."""
    # Single robot - no operations needed
    assert min_operations_to_equalize([5]) == 0
    # Two robots - median is either
    assert min_operations_to_equalize([1, 3]) == 2  # |1-1| + |3-1| = 2 or |1-3| + |3-3| = 2
    # Three robots - median is middle
    assert min_operations_to_equalize([1, 2, 3]) == 2  # median=2, |1-2|+|2-2|+|3-2| = 2
    print("Basic tests passed")


def test_odd_count():
    """Test odd number of robots."""
    # [1, 2, 5, 8, 9] median=5, sum=4+3+0+3+4=14
    assert min_operations_to_equalize([1, 2, 5, 8, 9]) == 14
    # [10, 20, 30] median=20, sum=10+0+10=20
    assert min_operations_to_equalize([10, 20, 30]) == 20
    print("Odd count tests passed")


def test_even_count():
    """Test even number of robots."""
    # [1, 2, 3, 4] median can be 2 or 3, sum = 4
    assert min_operations_to_equalize([1, 2, 3, 4]) == 4
    # [5, 10] median=5 or 10, sum=5
    assert min_operations_to_equalize([5, 10]) == 5
    print("Even count tests passed")


def test_duplicates():
    """Test with duplicate values."""
    assert min_operations_to_equalize([5, 5, 5]) == 0
    assert min_operations_to_equalize([1, 1, 2, 2]) == 2
    print("Duplicate tests passed")


def test_negative_values():
    """Test with negative values."""
    # [-2, -1, 0, 1, 2] median=0, sum=2+1+0+1+2=6
    assert min_operations_to_equalize([-2, -1, 0, 1, 2]) == 6
    print("Negative value tests passed")


def test_large_input():
    """Test larger input."""
    powers = list(range(1, 101))  # 1 to 100
    # median is 50 or 51, sum = 2*(1+2+...+49) + 50 = 2500
    expected = sum(abs(x - 50) for x in powers)
    assert min_operations_to_equalize(powers) == expected
    print("Large input test passed")


def run_all_tests():
    """Run all tests."""
    test_basic()
    test_odd_count()
    test_even_count()
    test_duplicates()
    test_negative_values()
    test_large_input()
    print("\nAll Q2 tests passed!")


if __name__ == "__main__":
    run_all_tests()