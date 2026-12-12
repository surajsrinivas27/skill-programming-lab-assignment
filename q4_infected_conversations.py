#!/usr/bin/env python3
"""
Infected Conversations (findTime)

Problem:
Given a string representing a conversation, where one character is "infected"
and can terminate its left neighbor under specific rules.
Each second, all valid termination decisions happen simultaneously.
Simulate until no further termination can happen.
Return the elapsed number of seconds.

Input format (from reference):
- t test cases
- For each test case: a string s and an infected character c
  (format may vary - investigate reference implementation)

The reference implementation:
- Builds a linked list of characters
- Each character has an "infected" status
- At each time step, simultaneously check all characters
- If a character is infected, it terminates its left neighbor
- After all terminations in a step, update the string
- Count seconds until no more changes

Approach:
- Use a doubly linked list for efficient simultaneous removals
- At each second, identify all characters that will be removed
- Remove them simultaneously
- Continue until no removals occur
- Return the number of seconds elapsed

Time Complexity: O(n * t) where n is string length, t is number of seconds
Space Complexity: O(n) for linked list
"""

import sys


class Node:
    """Doubly linked list node for efficient simultaneous removal."""
    __slots__ = ('char', 'infected', 'prev', 'next', 'removed')

    def __init__(self, char: str, infected: bool = False):
        self.char = char
        self.infected = infected
        self.prev = None
        self.next = None
        self.removed = False


def find_time(s: str, infected_char: str) -> int:
    """
    Simulate simultaneous termination process.

    Args:
        s: Input string representing conversation
        infected_char: Character that is initially infected

    Returns:
        Number of seconds until no more terminations possible
    """
    if not s:
        return 0

    # Build doubly linked list
    nodes = [Node(c, c == infected_char) for c in s]
    for i in range(len(nodes)):
        if i > 0:
            nodes[i].prev = nodes[i - 1]
        if i < len(nodes) - 1:
            nodes[i].next = nodes[i + 1]

    head = nodes[0]
    seconds = 0

    while True:
        # Find all nodes to be removed this second (simultaneous)
        to_remove = []
        current = head

        while current:
            # A node can be terminated if its right neighbor is infected
            # and it hasn't been removed yet
            if current.next and current.next.infected and not current.removed:
                to_remove.append(current)
            current = current.next

        # If no removals this second, we're done
        if not to_remove:
            break

        # Simultaneously remove all marked nodes
        for node in to_remove:
            node.removed = True
            # Update linked list pointers
            if node.prev:
                node.prev.next = node.next
            if node.next:
                node.next.prev = node.prev
            # If removing head, update head
            if node is head:
                head = node.next

        seconds += 1

        # Optimization: if only one node left or no infected nodes can terminate,
        # we can break early
        # Check if any infected node has a left neighbor
        current = head
        has_potential = False
        while current:
            if current.infected and current.prev and not current.prev.removed:
                has_potential = True
                break
            current = current.next

        if not has_potential:
            break

    return seconds


def solve():
    """Read input from stdin and output the result."""
    data = sys.stdin.read().strip().split()
    if not data:
        return

    # Input format assumption:
    # t test cases
    # For each test case: string and infected character
    # Format could be: n string infected_char or just string infected_char
    # We'll try to parse flexibly

    t = int(data[0])
    idx = 1
    results = []

    for _ in range(t):
        if idx < len(data):
            # Try to parse - could be string then char, or n string char
            # If next token is a single char and the one after doesn't exist
            # or looks like next test case, handle appropriately

            # Heuristic: if the remaining tokens for this test case
            # suggest a string + char format
            s = data[idx]
            idx += 1

            infected_char = 'a'  # default
            if idx < len(data):
                # Check if this looks like an infected char (single char)
                if len(data[idx]) == 1:
                    infected_char = data[idx]
                    idx += 1

            results.append(str(find_time(s, infected_char)))

    sys.stdout.write('\n'.join(results))


if __name__ == "__main__":
    solve()