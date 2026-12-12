#!/usr/bin/env python3
"""
Tests for Non-Overlapping File Transfers (Minimum Schedules with separation)
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from q3_file_transfers import min_schedules


def test_no_intervals():
    """Test empty input."""
    assert min_schedules([]) == 0
    print("Empty input test passed")


def test_single_interval():
    """Test single interval."""
    assert min_schedules([(1, 3)]) == 1
    assert min_schedules([(5, 10)]) == 1
    print("Single interval test passed")


def test_non_overlapping():
    """Test non-overlapping intervals (with separation)."""
    # [1,2] and [4,5] - separated by 1 unit (2+1 < 4 is false, 2+1=3 < 4 is true)
    # Effective: [1,3] and [4,6] - no overlap
    assert min_schedules([(1, 2), (4, 5)]) == 1
    # [1,3] and [5,6] - separated by 1 unit
    assert min_schedules([(1, 3), (5, 6)]) == 1
    print("Non-overlapping test passed")


def test_overlapping():
    """Test overlapping intervals."""
    # [1,3] and [2,4] overlap
    assert min_schedules([(1, 3), (2, 4)]) == 2
    # [1,5] and [3,7] overlap
    assert min_schedules([(1, 5), (3, 7)]) == 2
    print("Overlapping test passed")


def test_within_one_unit():
    """Test intervals within one unit of separation (conflict)."""
    # [1,2] and [3,4] - only separated by 0 units (2+1=3, 3 is start)
    # Effective: [1,3] and [3,5] - overlap at 3
    assert min_schedules([(1, 2), (3, 4)]) == 2
    # [1,3] and [4,5] - separated by exactly 1 unit (3+1=4)
    # Effective: [1,4] and [4,6] - overlap at 4
    assert min_schedules([(1, 3), (4, 5)]) == 2
    print("Within one unit test passed")


def test_multiple_intervals():
    """Test multiple intervals."""
    # All overlapping at point 3
    # [1,3] -> eff [1,4], [2,3] -> eff [2,4], [3,4] -> eff [3,5]
    # Max overlap at 3 is 3
    assert min_schedules([(1, 3), (2, 3), (3, 4)]) == 3
    print("Multiple intervals test passed")


def test_chain():
    """Test chain of intervals."""
    # [1,2], [2,3], [3,4], [4,5] - each adjacent pair conflicts
    # All need separate schedules = 2 max at any point
    # Wait: eff [1,3], [2,4], [3,5], [4,6]
    # At point 2: [1,3] and [2,4] -> 2
    # At point 3: [1,3], [2,4], [3,5] -> 3
    # At point 4: [2,4], [3,5], [4,6] -> 3
    assert min_schedules([(1, 2), (2, 3), (3, 4), (4, 5)]) == 3
    print("Chain test passed")


def test_sweep_line_order():
    """Test that end events processed before start at same position."""
    # [1,2] and [3,4] - eff [1,3] and [3,5]
    # At position 3: end of first (-1), start of second (+1)
    # Should process -1 first -> current=0, then +1 -> current=1
    # Max overlap = 1 (no conflict in this interpretation? Wait...)
    # Actually effective intervals are [1, 3] and [3, 5]
    # They share point 3, so they DO overlap
    # Events: (1,+1), (4,-1) for first; (3,+1), (5,-1) for second
    # Sorted: (1,+1), (3,+1), (4,-1), (5,-1)
    # At 3: current becomes 2, max=2
    assert min_schedules([(1, 2), (3, 4)]) == 2
    print("Sweep line order test passed")


def run_all_tests():
    """Run all tests."""
    test_no_intervals()
    test_single_interval()
    test_non_overlapping()
    test_overlapping()
    test_within_one_unit()
    test_multiple_intervals()
    test_chain()
    test_sweep_line_order()
    print("\nAll Q3 tests passed!")


if __name__ == "__main__":
    run_all_tests()