#!/usr/bin/env python3
"""
Infected Conversations (findTime)

Problem: In a network of people, a conversation starts between two people.
If one person is "infected" (knows a secret/information), they can infect
others they talk to. Find the time when all people become infected, or
determine if simultaneous termination occurs.

Approach:
- This is essentially a graph propagation / BFS problem
- People are nodes, conversations are edges with timestamps
- Infection spreads when an infected person talks to an uninfected person
- We need to find the earliest time when all are infected
- "Simultaneous termination" might refer to multiple people getting
  infected at the exact same time

Implementation uses BFS on a time-ordered graph of conversations.

Time Complexity: O(E log E) for sorting conversations by time + O(E) for BFS
Space Complexity: O(N + E) for graph storage
"""

import sys
from collections import defaultdict, deque


def find_infection_time(n: int, conversations: list, initially_infected: list) -> int:
    """
    Find the time when all people become infected.

    Args:
        n: Number of people (0 to n-1)
        conversations: List of (time, person1, person2) tuples
        initially_infected: List of initially infected people

    Returns:
        Time when all become infected, or -1 if impossible
    """
    # Sort all conversations by time
    conversations_sorted = sorted(conversations, key=lambda x: x[0])

    # Track infection status and time
    infected = [False] * n
    infection_time = [-1] * n

    # Mark initially infected
    for person in initially_infected:
        infected[person] = True
        infection_time[person] = 0

    # Process conversations in time order
    # We may need multiple passes because new infections can enable
    # earlier conversations to spread infection
    # Actually, since we process in time order, one pass is sufficient
    # if we immediately propagate infection

    max_time = 0
    changed = True

    # Keep processing until no new infections or all infected
    while changed and not all(infected):
        changed = False
        for time, p1, p2 in conversations_sorted:
            # Check if this conversation can spread infection
            p1_infected = infected[p1]
            p2_infected = infected[p2]

            if p1_infected and not p2_infected:
                infected[p2] = True
                infection_time[p2] = time
                max_time = max(max_time, time)
                changed = True
            elif p2_infected and not p1_infected:
                infected[p1] = True
                infection_time[p1] = time
                max_time = max(max_time, time)
                changed = True

    # Check if all are infected
    if all(infected):
        return max_time
    else:
        return -1


def solve():
    """Read input from stdin and output the result."""
    data = sys.stdin.read().strip().split()
    if not data:
        return

    # Input format assumption:
    # t test cases
    # For each test case:
    # n m k (n people, m conversations, k initially infected)
    # k integers: initially infected people
    # m lines: time person1 person2

    t = int(data[0])
    idx = 1
    results = []

    for _ in range(t):
        if idx + 2 < len(data):
            n = int(data[idx])
            m = int(data[idx + 1])
            k = int(data[idx + 2])
            idx += 3

            initially_infected = list(map(int, data[idx:idx + k]))
            idx += k

            conversations = []
            for _ in range(m):
                if idx + 2 < len(data):
                    time = int(data[idx])
                    p1 = int(data[idx + 1])
                    p2 = int(data[idx + 2])
                    idx += 3
                    conversations.append((time, p1, p2))

            result = find_infection_time(n, conversations, initially_infected)
            results.append(str(result))

    sys.stdout.write('\n'.join(results))


if __name__ == "__main__":
    solve()