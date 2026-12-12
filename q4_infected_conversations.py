#!/usr/bin/env python3
"""
Infected Conversations (findTime)

Problem:
Given a string representing a conversation and an infected character,
simulate a process where each second, all infected characters simultaneously
terminate their left neighbor. Terminations within a second happen
simultaneously. Return the number of seconds until no more terminations
can occur.

Input Format (from reference implementation):
- Exactly two tokens: conversation string and infected character
- NO test case count
- Each execution processes one test case

Examples:
Input: bbbb b
Output: 1

Input: abcd e
Output: 0

Input: abcdaed d
Output: 3

Optimized Approach (O(n) target):
- Use previous and next index arrays for O(1) neighbor access
- Alive status array to track removed characters
- List of currently infected positions
- Simultaneous removal decisions collected before updates
- This avoids O(n) scans per second by only checking active infected positions

Time Complexity: O(n) total processing where supported by algorithm
Space Complexity: O(n) for index arrays and status tracking
"""

import sys


def find_time(s: str, infected_char: str) -> int:
    """
    Simulate simultaneous termination process efficiently.

    Args:
        s: Input string representing conversation
        infected_char: Character that is initially infected

    Returns:
        Number of seconds until no more terminations possible
    """
    n = len(s)
    if n == 0:
        return 0

    # Initialize arrays
    # prev[i] = index of left neighbor, -1 if none
    # next[i] = index of right neighbor, -1 if none
    # alive[i] = whether character at index i is still alive
    # infected[i] = whether character at index i is infected
    prev = [i - 1 for i in range(n)]
    nxt = [i + 1 if i + 1 < n else -1 for i in range(n)]
    alive = [True] * n
    infected = [c == infected_char for c in s]

    # Current set of infected positions
    current_infected = [i for i in range(n) if infected[i]]

    seconds = 0

    while True:
        # Find all positions to remove this second (simultaneous)
        to_remove = set()

        # Only check currently infected positions for potential terminations
        for pos in current_infected:
            left = prev[pos]
            if left != -1 and alive[left]:
                to_remove.add(left)

        if not to_remove:
            break

        # Simultaneously remove all marked positions
        for pos in to_remove:
            alive[pos] = False
            # Update linked list: connect left and right neighbors
            left = prev[pos]
            right = nxt[pos]
            if left != -1:
                nxt[left] = right
            if right != -1:
                prev[right] = left

        # Update infected positions: keep only alive infected
        # Note: infection status persists through removals
        # The infected characters themselves don't change, only their neighbors
        new_infected = []
        for pos in current_infected:
            if alive[pos]:
                new_infected.append(pos)
        current_infected = new_infected

        seconds += 1

        # Early termination: if no alive infected has an alive left neighbor
        has_potential = False
        for pos in current_infected:
            left = prev[pos]
            if left != -1 and alive[left]:
                has_potential = True
                break
        if not has_potential:
            break

    return seconds


def solve():
    """Read input from stdin and output the result."""
    data = sys.stdin.read().strip().split()
    if not data:
        return

    # Input format: exactly two tokens - string and infected character
    if len(data) < 2:
        return

    s = data[0]
    infected_char = data[1]

    result = find_time(s, infected_char)
    sys.stdout.write(str(result))


if __name__ == "__main__":
    solve()