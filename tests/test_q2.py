#!/usr/bin/env python3
"""
Tests for Robot Power Equalization
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from q2_robot_power_equalization import robot_power_equalization


def test_basic():
    """Test basic cases."""
    # Already equal
    assert robot_power_equalization([5, 5, 5]) == 0
    # Simple transfer
    assert robot_power_equalization([3, 5]) == 1  # target=4, diff=1
    assert robot_power_equalization([1, 2, 3]) == 1  # target=2, diff=1
    print("Basic tests passed")


def test_impossible():
    """Test impossible cases."""
    # Sum not divisible by n
    assert robot_power_equalization([1, 2]) == -1  # sum=3, n=2
    assert robot_power_equalization([1, 1, 1, 2]) == -1  # sum=5, n=4
    print("Impossible tests passed")


def test_larger_cases():
    """Test larger cases."""
    # [10, 0, 0] -> target = 10/3 not integer -> -1
    assert robot_power_equalization([10, 0, 0]) == -1
    # [6, 0, 0] -> target = 2, ops = (6-2) + 0 + 0 = 4
    assert robot_power_equalization([6, 0, 0]) == 4
    # [4, 4, 4, 4] -> target = 4, ops = 0
    assert robot_power_equalization([4, 4, 4, 4]) == 0
    print("Larger case tests passed")


def test_edge_cases():
    """Test edge cases."""
    assert robot_power_equalization([0]) == 0
    assert robot_power_equalization([100]) == 0
    assert robot_power_equalization([0, 0, 0]) == 0
    print("Edge case tests passed")


def run_all_tests():
    """Run all tests."""
    test_basic()
    test_impossible()
    test_larger_cases()
    test_edge_cases()
    print("\nAll Q2 tests passed!")


if __name__ == "__main__":
    run_all_tests()