#!/usr/bin/env python3
"""
Tests for Integer to Roman Numeral Conversion
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from q5_roman_numerals import int_to_roman


def test_basic():
    """Test basic conversions."""
    assert int_to_roman(1) == "I"
    assert int_to_roman(2) == "II"
    assert int_to_roman(3) == "III"
    assert int_to_roman(4) == "IV"
    assert int_to_roman(5) == "V"
    assert int_to_roman(6) == "VI"
    assert int_to_roman(9) == "IX"
    assert int_to_roman(10) == "X"
    print("Basic tests passed")


def test_subtractive():
    """Test subtractive notation cases."""
    assert int_to_roman(4) == "IV"
    assert int_to_roman(9) == "IX"
    assert int_to_roman(40) == "XL"
    assert int_to_roman(90) == "XC"
    assert int_to_roman(400) == "CD"
    assert int_to_roman(900) == "CM"
    print("Subtractive notation tests passed")


def test_standard_cases():
    """Test standard known values."""
    assert int_to_roman(58) == "LVIII"  # 50 + 5 + 3
    assert int_to_roman(1994) == "MCMXCIV"  # 1000 + 900 + 90 + 4
    assert int_to_roman(3999) == "MMMCMXCIX"  # Max standard
    print("Standard cases passed")


def test_powers_of_ten():
    """Test powers of ten."""
    assert int_to_roman(10) == "X"
    assert int_to_roman(100) == "C"
    assert int_to_roman(1000) == "M"
    print("Powers of ten tests passed")


def test_range_boundaries():
    """Test range boundaries."""
    # Minimum
    assert int_to_roman(1) == "I"
    # Maximum standard
    assert int_to_roman(3999) == "MMMCMXCIX"
    print("Range boundary tests passed")


def test_random_values():
    """Test various random values."""
    test_cases = {
        7: "VII",
        12: "XII",
        16: "XVI",
        23: "XXIII",
        44: "XLIV",
        49: "XLIX",
        88: "LXXXVIII",
        99: "XCIX",
        444: "CDXLIV",
        888: "DCCCLXXXVIII",
        1444: "MCDXLIV",
        1999: "MCMXCIX",
        2000: "MM",
        2024: "MMXXIV",
        3000: "MMM",
    }

    for num, expected in test_cases.items():
        assert int_to_roman(num) == expected, f"Failed for {num}: got {int_to_roman(num)}, expected {expected}"

    print("Random value tests passed")


def test_up_to_1000():
    """Test values up to 1000 (mentioned in reference report)."""
    test_cases = {
        100: "C",
        500: "D",
        900: "CM",
        1000: "M",
    }

    for num, expected in test_cases.items():
        assert int_to_roman(num) == expected, f"Failed for {num}: got {int_to_roman(num)}, expected {expected}"

    print("Up to 1000 tests passed")


def run_all_tests():
    """Run all tests."""
    test_basic()
    test_subtractive()
    test_standard_cases()
    test_powers_of_ten()
    test_range_boundaries()
    test_random_values()
    test_up_to_1000()
    print("\nAll Q5 tests passed!")


if __name__ == "__main__":
    run_all_tests()