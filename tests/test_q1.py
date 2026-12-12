#!/usr/bin/env python3
"""
Tests for Substring Removal Game (Vowel-based)
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from q1_substring_removal_game import substring_removal_game, has_vowel


def test_vowel_detection():
    """Test vowel detection."""
    assert has_vowel("hello") == True
    assert has_vowel("world") == True
    assert has_vowel("rhythm") == False
    assert has_vowel("") == False
    assert has_vowel("AEIOU") == True
    assert has_vowel("aeiou") == True
    assert has_vowel("bcdfg") == False
    print("Vowel detection tests passed")


def test_alex_wins():
    """Test cases where Alex wins (has vowel)."""
    assert substring_removal_game("a") == "Alex"
    assert substring_removal_game("hello") == "Alex"
    assert substring_removal_game("AEIOU") == "Alex"
    assert substring_removal_game("abc") == "Alex"
    print("Alex wins tests passed")


def test_chris_wins():
    """Test cases where Chris wins (no vowel)."""
    assert substring_removal_game("") == "Chris"
    assert substring_removal_game("bcdfg") == "Chris"
    assert substring_removal_game("rhythm") == "Chris"
    assert substring_removal_game("xyz") == "Chris"
    print("Chris wins tests passed")


def test_edge_cases():
    """Test edge cases."""
    assert substring_removal_game("a") == "Alex"
    assert substring_removal_game("b") == "Chris"
    assert substring_removal_game("aa") == "Alex"
    assert substring_removal_game("bb") == "Chris"
    print("Edge case tests passed")


def run_all_tests():
    """Run all tests."""
    test_vowel_detection()
    test_alex_wins()
    test_chris_wins()
    test_edge_cases()
    print("\nAll Q1 tests passed!")


if __name__ == "__main__":
    run_all_tests()