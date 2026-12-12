#!/usr/bin/env python3
"""
Tests for Infected Conversations (findTime)
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from q4_infected_conversations import find_infection_time


def test_basic():
    """Test basic infection spread."""
    # 3 people, 2 conversations
    # Initially: person 0 infected
    # Conversations: (time=1, 0-1), (time=2, 1-2)
    # Result: at time 1, person 1 infected; at time 2, person 2 infected
    n = 3
    conversations = [(1, 0, 1), (2, 1, 2)]
    initially_infected = [0]
    assert find_infection_time(n, conversations, initially_infected) == 2
    print("Basic test passed")


def test_multiple_initially_infected():
    """Test multiple initially infected people."""
    n = 4
    conversations = [(1, 0, 1), (2, 2, 3)]
    initially_infected = [0, 2]
    # Both conversations happen, 1 gets infected at 1, 3 gets infected at 2
    assert find_infection_time(n, conversations, initially_infected) == 2
    print("Multiple initially infected test passed")


def test_impossible():
    """Test impossible to infect all."""
    n = 4
    conversations = [(1, 0, 1), (2, 1, 2)]
    initially_infected = [0]
    # Person 3 never gets infected
    assert find_infection_time(n, conversations, initially_infected) == -1
    print("Impossible test passed")


def test_simultaneous():
    """Test simultaneous infection."""
    n = 3
    conversations = [(5, 0, 1), (5, 0, 2)]
    initially_infected = [0]
    # Both 1 and 2 get infected at time 5 simultaneously
    assert find_infection_time(n, conversations, initially_infected) == 5
    print("Simultaneous infection test passed")


def test_already_infected():
    """Test when all already infected."""
    n = 3
    conversations = []
    initially_infected = [0, 1, 2]
    assert find_infection_time(n, conversations, initially_infected) == 0
    print("Already all infected test passed")


def test_complex():
    """Test more complex scenario."""
    n = 5
    conversations = [
        (1, 0, 1),
        (2, 1, 2),
        (3, 2, 3),
        (4, 3, 4),
        (10, 0, 4)  # later conversation
    ]
    initially_infected = [0]
    # Chain: 0->1 at 1, 1->2 at 2, 2->3 at 3, 3->4 at 4
    assert find_infection_time(n, conversations, initially_infected) == 4
    print("Complex test passed")


def test_out_of_order_conversations():
    """Test conversations not sorted by time in input."""
    n = 4
    conversations = [
        (10, 2, 3),  # later
        (1, 0, 1),   # first
        (5, 1, 2)    # middle
    ]
    initially_infected = [0]
    # 0->1 at 1, 1->2 at 5, 2->3 at 10
    assert find_infection_time(n, conversations, initially_infected) == 10
    print("Out of order test passed")


def run_all_tests():
    """Run all tests."""
    test_basic()
    test_multiple_initially_infected()
    test_impossible()
    test_simultaneous()
    test_already_infected()
    test_complex()
    test_out_of_order_conversations()
    print("\nAll Q4 tests passed!")


if __name__ == "__main__":
    run_all_tests()