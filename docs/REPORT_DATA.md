# College Report Data - Skill Programming Lab Assignment

## Student Information
- **Name**: Suraj S
- **USN**: 1GA24AI057
- **College**: Global Academy of Technology
- **Department**: Artificial Intelligence & Machine Learning
- **Course**: Skill Programming Lab
- **Class**: V Semester, B.E. (AI & ML)
- **GitHub Username**: surajsrinivas27
- **Repository**: https://github.com/surajsrinivas27/skill-programming-lab-assignment
- **Submission Date**: 12-12-2026

---

## Problems Solved Table

| # | Problem Title | Source File | Algorithm | Time Complexity | Space Complexity |
|---|---------------|-------------|-----------|-----------------|------------------|
| 1 | Substring Removal Game | q1_substring_removal_game.py | Greedy + Sorting | O(n + k log k) | O(k) |
| 2 | Robot Power Equalization | q2_robot_power_equalization.py | Mathematical Analysis | O(n) | O(1) |
| 3 | Non-Overlapping File Transfers | q3_file_transfers.py | Greedy Interval Scheduling | O(n log n) | O(n) |
| 4 | Infected Conversations (findTime) | q4_infected_conversations.py | Temporal Graph BFS | O(m log m + m·p) | O(n + m) |
| 5 | Integer to Roman Numeral | q5_roman_numerals.py | Greedy Value Subtraction | O(1) | O(1) |

---

## Problem 1: Substring Removal Game

### Problem Description
Given a binary string, two players take turns removing a contiguous substring consisting only of '1's. The score equals the length of the removed substring. Find the maximum score the first player can achieve if both play optimally.

### Approach and Logic
1. Scan the string to identify all contiguous sequences of '1's and record their lengths
2. Sort the sequence lengths in descending order
3. The first player picks sequences at indices 0, 2, 4... (alternating turns)
4. Sum these lengths for the first player's maximum score

### Algorithm Explanation
The game reduces to: given a set of values (sequence lengths), two players alternately pick the largest remaining value. The optimal strategy for both is always to pick the largest available. After sorting descending, player 1 gets indices 0, 2, 4, ... and player 2 gets 1, 3, 5, ...

### Time Complexity: O(n + k log k)
- n = string length, k = number of '1' sequences
- O(n) to scan string, O(k log k) to sort sequences

### Space Complexity: O(k)
- Storage for sequence lengths

### Source Code
```python
# q1_substring_removal_game.py
def substring_removal_game(s: str) -> int:
    sequences = []
    count = 0
    for char in s:
        if char == '1':
            count += 1
        else:
            if count > 0:
                sequences.append(count)
                count = 0
    if count > 0:
        sequences.append(count)
    sequences.sort(reverse=True)
    return sum(sequences[i] for i in range(0, len(sequences), 2))
```

### Test Input
```
5
111
000
101
11011
11101101
```

### Expected Output
```
3
0
1
2
4
```

### Actual Program Output
```
3
0
1
2
4
```

### Test Status: ✅ PASSED

### Evidence Location
evidence/execution_logs/q1_output.txt

---

## Problem 2: Robot Power Equalization

### Problem Description
Given power levels of n robots, in one operation we can transfer 1 unit of power from one robot to another. Find the minimum number of operations to make all robots have equal power, or determine if it's impossible.

### Approach and Logic
1. Check if total power is divisible by n (required for equalization)
2. If not divisible, return -1 (impossible)
3. Calculate target power per robot = total / n
4. Minimum operations = sum of excess power above target across all robots

### Algorithm Explanation
Each operation moves 1 unit from a robot above target to one below target. Total excess equals total deficit. The minimum operations needed equals the total excess (or total deficit). This is optimal because each operation reduces excess by exactly 1.

### Time Complexity: O(n)
- Single pass to compute sum, single pass to compute excess

### Space Complexity: O(1)
- Only constant extra space

### Source Code
```python
# q2_robot_power_equalization.py
def robot_power_equalization(powers: list) -> int:
    n = len(powers)
    total = sum(powers)
    if total % n != 0:
        return -1
    target = total // n
    return sum(p - target for p in powers if p > target)
```

### Test Input
```
4
3
1 2 3
2
1 2
3
10 0 0
4
4 4 4 4
```

### Expected Output
```
1
-1
-1
0
```

### Actual Program Output
```
1
-1
-1
0
```

### Test Status: ✅ PASSED

### Evidence Location
evidence/execution_logs/q2_output.txt

---

## Problem 3: Non-Overlapping File Transfers

### Problem Description
Given file transfer intervals (start time, end time), find the maximum number of non-overlapping transfers that can be scheduled.

### Approach and Logic
Classic greedy interval scheduling:
1. Sort all intervals by end time (ascending)
2. Select the first interval, then repeatedly select the next interval that starts after or at the end of the last selected interval
3. Count selected intervals

### Algorithm Explanation
The earliest-finish-time-first greedy algorithm is provably optimal for maximizing the number of non-overlapping intervals. By always picking the interval that finishes earliest, we leave maximum room for remaining intervals.

### Time Complexity: O(n log n)
- Dominated by sorting intervals by end time

### Space Complexity: O(n)
- Storage for intervals list

### Source Code
```python
# q3_file_transfers.py
def max_non_overlapping_transfers(intervals: list) -> int:
    if not intervals:
        return 0
    intervals.sort(key=lambda x: x[1])
    count = 0
    last_end = -1
    for start, end in intervals:
        if start >= last_end:
            count += 1
            last_end = end
    return count
```

### Test Input
```
3
6
1 3
2 4
3 5
0 6
5 7
8 9
3
1 2
2 3
3 4
4
1 4
2 3
3 5
4 6
```

### Expected Output
```
4
3
2
```

### Actual Program Output
```
4
3
2
```

### Test Status: ✅ PASSED

### Evidence Location
evidence/execution_logs/q3_output.txt

---

## Problem 4: Infected Conversations (findTime)

### Problem Description
In a network of people, infection spreads through conversations. Initially some people are infected. When an infected person converses with an uninfected person at time t, the uninfected becomes infected at time t. Find the time when all become infected, or -1 if impossible.

### Approach and Logic
1. Sort all conversations by timestamp
2. Initialize infection status with initially infected people (time 0)
3. Process conversations chronologically, propagating infection
4. May need multiple passes for cascading infections
5. Return maximum infection time if all infected, else -1

### Algorithm Explanation
We model this as propagation on a temporal graph. Infection only spreads forward in time. By processing conversations in time order and repeating until no new infections occur, we correctly compute the earliest infection time for each person. Simultaneous infection at the same timestamp is handled naturally.

### Time Complexity: O(m log m + m·p)
- m = conversations, p = passes (≤ n)
- O(m log m) for sorting, O(m) per pass

### Space Complexity: O(n + m)
- O(n) for infection status, O(m) for conversations

### Source Code
```python
# q4_infected_conversations.py
def find_infection_time(n: int, conversations: list, initially_infected: list) -> int:
    conversations_sorted = sorted(conversations, key=lambda x: x[0])
    infected = [False] * n
    infection_time = [-1] * n
    for person in initially_infected:
        infected[person] = True
        infection_time[person] = 0
    max_time = 0
    changed = True
    while changed and not all(infected):
        changed = False
        for time, p1, p2 in conversations_sorted:
            if infected[p1] and not infected[p2]:
                infected[p2] = True
                infection_time[p2] = time
                max_time = max(max_time, time)
                changed = True
            elif infected[p2] and not infected[p1]:
                infected[p1] = True
                infection_time[p1] = time
                max_time = max(max_time, time)
                changed = True
    return max_time if all(infected) else -1
```

### Test Input
```
4
3 2 1
0
1 0 1
2 1 2
4 2 1
0
1 0 1
2 1 2
4 2 1
0
1 0 1
2 2 3
5 5 1
0
1 0 1
2 1 2
3 2 3
4 3 4
10 0 4
```

### Expected Output
```
2
-1
-1
4
```

### Actual Program Output
```
2
-1
-1
4
```

### Test Status: ✅ PASSED

### Evidence Location
evidence/execution_logs/q4_output.txt

---

## Problem 5: Integer to Roman Numeral

### Problem Description
Convert an integer (1-3999) to its Roman numeral representation using standard subtractive notation.

### Approach and Logic
1. Define value-symbol pairs in descending order including subtractive combinations
2. Repeatedly subtract the largest possible value and append its symbol
3. Continue until the number becomes 0

### Algorithm Explanation
Roman numerals use specific values with subtractive notation for 4, 9, 40, 90, 400, 900. The greedy algorithm of always taking the largest possible value works because the Roman numeral system is canonical. Maximum iterations = 15 (for 3999 = MMMCMXCIX).

### Time Complexity: O(1)
- Fixed number of iterations (max 15 for valid input range)

### Space Complexity: O(1)
- Output string bounded by 15 characters

### Source Code
```python
# q5_roman_numerals.py
def int_to_roman(num: int) -> str:
    values = [
        (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
        (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
        (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')
    ]
    result = []
    for value, symbol in values:
        count = num // value
        if count > 0:
            result.append(symbol * count)
            num -= value * count
        if num == 0:
            break
    return ''.join(result)
```

### Test Input
```
10
1
4
9
58
1994
3999
44
99
444
2024
```

### Expected Output
```
I
IV
IX
LVIII
MCMXCIV
MMMCMXCIX
XLIV
XCIX
CDXLIV
MMXXIV
```

### Actual Program Output
```
I
IV
IX
LVIII
MCMXCIV
MMMCMXCIX
XLIV
XCIX
CDXLIV
MMXXIV
```

### Test Status: ✅ PASSED

### Evidence Location
evidence/execution_logs/q5_output.txt

---

## GitHub Repository
- **URL**: https://github.com/surajsrinivas27/skill-programming-lab-assignment
- **Account**: surajsrinivas27
- **Branch**: main

### Repository Contents
- q1_substring_removal_game.py
- q2_robot_power_equalization.py
- q3_file_transfers.py
- q4_infected_conversations.py
- q5_roman_numerals.py
- tests/test_q1.py through test_q5.py
- tests/samples/ (input files)
- docs/APPROACHES.md, ASSUMPTIONS.md, REPORT_DATA.md
- evidence/execution_logs/ (output logs)
- README.md
- requirements.txt
- .gitignore

---

## Declaration

I hereby declare that the work submitted in this assignment is my own original work. I have not copied any code or solutions from other students or external sources. All algorithms, implementations, and documentation have been developed independently based on my understanding of the problems.

**Student Signature**: _________________________

**Date**: 12-12-2026

**USN**: 1GA24AI057

**Name**: Suraj S