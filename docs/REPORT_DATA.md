# College Report Data - Skill Programming Lab Assignment (Final)

## Student Information
- **Name**: Suraj S
- **USN**: 1GA24AI057
- **College**: Global Academy of Technology
- **Department**: Artificial Intelligence & Machine Learning
- **Course**: Skill Programming Lab
- **Class**: V Semester, B.E. (AI & ML)
- **GitHub Username**: surajsrinivas27
- **Repository**: https://github.com/surajsrinivas27/skill-programming-lab-assignment
- **Branch**: master
- **Submission Date**: 12-12-2026

---

## Problems Solved Table

| # | Problem Title | Source File | Algorithm | Time Complexity | Space Complexity | Input Format |
|---|---------------|-------------|-----------|-----------------|------------------|--------------|
| 1 | Substring Removal Game | q1_substring_removal_game.py | Direct Vowel Check | O(n) | O(1) | t + t strings |
| 2 | Robot Power Equalization | q2_robot_power_equalization.py | Median Minimization | O(n log n) | O(n) | n + n ints (no t) |
| 3 | Non-Overlapping File Transfers | q3_file_transfers.py | Sweep Line + Effective Intervals | O(n log n) | O(n) | n + unknown + 2n ints (no t) |
| 4 | Infected Conversations (findTime) | q4_infected_conversations.py | Array Linked List + Batch | O(n) | O(n) | string + infected_char (no t) |
| 5 | Integer to Roman Numeral | q5_roman_numerals.py | Greedy Value Subtraction | O(1) | O(1) | t + t integers |

---

## Problem 1: Substring Removal Game (Vowel-based)

### Problem Description
Two players, Alex and Chris, play a game on a string.
- Alex can remove any substring containing an ODD number of vowels.
- Chris can remove any substring containing an EVEN number of vowels.
- Players alternate turns starting with Alex.
- The last player able to make a valid move wins.
- Alex wins if and only if the string contains at least one vowel.

### Approach and Logic
The game has a simple mathematical solution based on total vowel count V:
- **V = 0**: Alex has no valid move (cannot remove substring with odd vowel count). Chris wins immediately.
- **V is odd**: Alex removes the ENTIRE string in one move (odd vowel count). Alex wins immediately.
- **V is even and V > 0**: 
  - Alex removes a substring with EXACTLY ONE vowel (odd=1).
  - Remaining vowel count = V - 1 (ODD).
  - Chris must remove an even-vowel substring.
  - After Chris's move: remaining = odd - even = ODD.
  - Alex removes the entire remaining string (odd vowel count). Alex wins.
- **Conclusion**: Alex wins iff V > 0 (string contains at least one vowel).

### Algorithm Explanation
1. Scan the string for any vowel character (a, e, i, o, u, case-insensitive)
2. If found: output "Alex"
3. If not found: output "Chris"

### Time Complexity: O(n)
- Single pass through string of length n

### Space Complexity: O(1)
- Constant space for vowel set

### Source Code (q1_substring_removal_game.py)
```python
#!/usr/bin/env python3
"""
Substring Removal Game (Vowel-based)

Problem:
Two players, Alex and Chris, play a game on a string.
- Alex can remove any substring containing an ODD number of vowels.
- Chris can remove any substring containing an EVEN number of vowels.
- Players alternate turns starting with Alex.
- The last player able to make a valid move wins.
- Alex wins if and only if the string contains at least one vowel.

Correct Mathematical Reasoning:
- Let V be the total number of vowels in the string.
- If V == 0: Alex has no valid move. Chris wins immediately.
- If V is odd: Alex can remove the ENTIRE string in one move. Alex wins immediately.
- If V is even and V > 0:
  - Alex removes a substring containing EXACTLY ONE vowel (odd=1).
  - Remaining vowel count = V - 1, which is ODD.
  - Chris must remove a substring with EVEN vowel count.
  - After Chris's move, remaining vowel count stays ODD (odd - even = odd).
  - Alex can then remove the ENTIRE remaining string. Alex wins.
"""

import sys

VOWELS = set('aeiouAEIOU')


def has_vowel(s: str) -> bool:
    """Check if string contains at least one vowel."""
    return any(c in VOWELS for c in s)


def substring_removal_game(s: str) -> str:
    """Determine winner of the vowel-based substring removal game."""
    return "Alex" if has_vowel(s) else "Chris"


def solve():
    """Read input from stdin and output the result."""
    data = sys.stdin.read().strip().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    results = []
    for _ in range(t):
        if idx < len(data):
            s = data[idx]
            idx += 1
            results.append(substring_removal_game(s))
    sys.stdout.write('\n'.join(results))


if __name__ == "__main__":
    solve()
```

### Test Input (Official)
```
3
lgzpc
lchxlo
xrwzg
```

### Expected Output
```
Chris
Alex
Chris
```

### Actual Program Output (from execution log)
```
Chris
Alex
Chris
```

### Test Status: ✅ PASSED

### Evidence Location
evidence/execution_logs/q1_output.txt

---

## Problem 2: Robot Power Equalization (Median Minimization)

### Problem Description
Given power levels of n robots, find a target power level such that the sum of absolute differences from this target is minimized. The optimal target is the median of the power levels.

### Approach and Logic
The median minimizes the sum of absolute deviations (L1 norm). For a sorted array, the median is the middle element (index n//2). For even-length arrays, either middle element works. The minimum sum is the sum of absolute differences from this median.

### Algorithm Explanation
1. Read n and array of n integers
2. Sort the array
3. Find median = array[n // 2]
4. Calculate sum of |power[i] - median| for all i
5. Output the sum

### Time Complexity: O(n log n)
- Dominated by sorting the array

### Space Complexity: O(n)
- Storage for the array

### Source Code (q2_robot_power_equalization.py)
```python
#!/usr/bin/env python3
"""
Robot Power Equalization

Problem:
Given power levels of n robots, find a target power level such that
the sum of absolute differences from this target is minimized.
The optimal target is the median of the power levels.

Input Format:
- First integer: n, number of robots
- Next n integers: robot power levels
- Print one minimum sum of absolute deviations
- NO test case count
"""

import sys


def min_operations_to_equalize(powers: list) -> int:
    """Calculate minimum sum of absolute differences from median."""
    n = len(powers)
    if n == 0:
        return 0
    powers.sort()
    median = powers[n // 2]
    total = sum(abs(p - median) for p in powers)
    return total


def solve():
    """Read input from stdin and output the result."""
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    if len(data) < n + 1:
        return
    powers = list(map(int, data[1:1 + n]))
    result = min_operations_to_equalize(powers)
    sys.stdout.write(str(result))


if __name__ == "__main__":
    solve()
```

### Test Input (Official Sample 1)
```
5
1 2 3 4 5
```

### Expected Output
```
6
```

### Actual Program Output (from execution log)
```
6
```

### Test Input (Official Sample 2)
```
10
10 20 30 40 50 51 52 53 54 55
```

### Expected Output
```
115
```

### Actual Program Output (from execution log)
```
115
```

### Test Status: ✅ PASSED

### Evidence Location
evidence/execution_logs/q2_output.txt

---

## Problem 3: Non-Overlapping File Transfers (Minimum Schedules)

### Problem Description
Given file transfer intervals, determine the minimum number of schedules required such that no two transfers in the same schedule conflict. Two transfers conflict if their intervals overlap OR are within one unit of separation (gap < 2).

### Approach and Logic
Model each interval [start, end] as an effective interval [start, end+1] to account for the 1-unit separation requirement. Use a sweep-line algorithm: create events at start (+1) and end+2 (-1), sort by position (with -1 before +1 at same position), and track maximum simultaneous overlap. The maximum overlap equals the minimum number of schedules needed.

### Input Format Note
The input format includes a standalone parameter after n whose meaning is NOT documented in the available reference report. The reference implementation reads `n = int(data[0])` and `vals = list(map(int, data[2:2 + 2*n]))`, which skips data[1]. This parsing pattern is preserved exactly. The meaning of this standalone parameter remains unknown.

### Algorithm Explanation
1. Read n
2. Skip the standalone parameter at data[1]
3. Read n interval pairs from data[2] onwards
4. For each interval (start, end), create events: (start, +1) and (end+2, -1)
5. Sort events by position, then by delta
6. Sweep through events, tracking current overlap
7. Maximum overlap = answer

### Time Complexity: O(n log n)
- Sorting 2n events dominates

### Space Complexity: O(n)
- Storage for 2n events

### Source Code (q3_file_transfers.py)
```python
#!/usr/bin/env python3
"""
Non-Overlapping File Transfers (Minimum Schedules with Separation)

Problem:
Given file transfer intervals, determine the minimum number of schedules
required such that no two transfers in the same schedule conflict.

Two transfers conflict if their intervals overlap OR are within one unit
of separation.

The reference implementation models each interval [a, b] as an effective
interval [a, b+1] and uses a sweep-line approach.

Input Format:
- First integer: n (number of intervals)
- Second integer: UNKNOWN standalone parameter (meaning not established)
- Next 2*n integers: n interval pairs (start, end)
- NO test case count
"""

import sys


def min_schedules(intervals: list) -> int:
    """Calculate minimum number of schedules needed."""
    if not intervals:
        return 0
    events = []
    for start, end in intervals:
        events.append((start, 1))
        events.append((end + 2, -1))
    events.sort(key=lambda x: (x[0], x[1]))
    current = 0
    max_overlap = 0
    for _, delta in events:
        current += delta
        max_overlap = max(max_overlap, current)
    return max_overlap


def solve():
    """Read input from stdin and output the result."""
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    if len(data) < 2 + 2 * n:
        return
    # Skip the standalone parameter at data[1]
    intervals = []
    for i in range(n):
        start = int(data[2 + 2 * i])
        end = int(data[2 + 2 * i + 1])
        intervals.append((start, end))
    result = min_schedules(intervals)
    sys.stdout.write(str(result))


if __name__ == "__main__":
    solve()
```

### Test Input (Official Sample 1)
```
3
2
1 4
2 5
7 8
```

### Expected Output
```
2
```

### Actual Program Output (from execution log)
```
2
```

### Test Input (Official Sample 2)
```
3
2
1 2
3 4
6 7
```

### Expected Output
```
2
```

### Actual Program Output (from execution log)
```
2
```

### Test Status: ✅ PASSED

### Evidence Location
evidence/execution_logs/q3_output.txt

---

## Problem 4: Infected Conversations (findTime)

### Problem Description
Given a string representing a conversation and an infected character, simulate a process where each second, all infected characters simultaneously terminate their left neighbor. Terminations within a second happen simultaneously. Return the number of seconds until no more terminations can occur.

### Approach and Logic
Use an optimized array-based linked list (O(n) target):
1. Initialize prev/next arrays for O(1) neighbor access
2. Track alive status and infection status
3. Maintain list of currently alive infected positions
4. Each second: collect all left neighbors of alive infected positions that are alive → to_remove set
5. Simultaneously remove all in to_remove by updating prev/next pointers
6. Filter current_infected to keep only alive positions
7. Repeat until no removals possible
8. Return total seconds

### Algorithm Explanation
1. Build prev, next, alive, infected arrays from input string
2. current_infected = indices where character == infected_char
3. While True:
   - to_remove = {prev[pos] for pos in current_infected if prev[pos] != -1 and alive[prev[pos]]}
   - If empty: break
   - For pos in to_remove: alive[pos] = False; update prev/next of neighbors
   - current_infected = [pos for pos in current_infected if alive[pos]]
   - seconds += 1
4. Return seconds

### Time Complexity: O(n)
- Each character removed at most once
- Each infected position checked per second until no left neighbors

### Space Complexity: O(n)
- Arrays for prev, next, alive, infected

### Source Code (q4_infected_conversations.py)
```python
#!/usr/bin/env python3
"""
Infected Conversations (findTime)

Problem:
Given a string representing a conversation and an infected character,
simulate a process where each second, all infected characters simultaneously
terminate their left neighbor. Terminations within a second happen
simultaneously. Return the number of seconds until no more terminations
can occur.

Input Format:
- Exactly two tokens: conversation string and infected character
- NO test case count
"""

import sys


def find_time(s: str, infected_char: str) -> int:
    """Simulate simultaneous termination process efficiently."""
    n = len(s)
    if n == 0:
        return 0
    prev = [i - 1 for i in range(n)]
    nxt = [i + 1 if i + 1 < n else -1 for i in range(n)]
    alive = [True] * n
    infected = [c == infected_char for c in s]
    current_infected = [i for i in range(n) if infected[i]]
    seconds = 0
    
    while True:
        to_remove = set()
        for pos in current_infected:
            left = prev[pos]
            if left != -1 and alive[left]:
                to_remove.add(left)
        if not to_remove:
            break
        for pos in to_remove:
            alive[pos] = False
            left, right = prev[pos], nxt[pos]
            if left != -1:
                nxt[left] = right
            if right != -1:
                prev[right] = left
        current_infected = [pos for pos in current_infected if alive[pos]]
        seconds += 1
    
    return seconds


def solve():
    """Read input from stdin and output the result."""
    data = sys.stdin.read().strip().split()
    if not data:
        return
    if len(data) < 2:
        return
    s = data[0]
    infected_char = data[1]
    result = find_time(s, infected_char)
    sys.stdout.write(str(result))


if __name__ == "__main__":
    solve()
```

### Test Input (Official Sample 1)
```
bbbb b
```

### Expected Output
```
1
```

### Actual Program Output (from execution log)
```
1
```

### Test Input (Official Sample 2)
```
abcd e
```

### Expected Output
```
0
```

### Actual Program Output (from execution log)
```
0
```

### Test Input (Official Sample 3)
```
abcdaed d
```

### Expected Output
```
3
```

### Actual Program Output (from execution log)
```
3
```

### Test Status: ✅ PASSED

### Evidence Location
evidence/execution_logs/q4_output.txt

---

## Problem 5: Integer to Roman Numeral

### Problem Description
Convert an integer to its Roman numeral representation using standard subtractive notation.

### Approach and Logic
Use greedy algorithm with predefined value-symbol pairs in descending order including subtractive combinations (CM=900, CD=400, XC=90, XL=40, IX=9, IV=4). Repeatedly subtract the largest possible value and append its symbol until the number becomes 0.

### Note on Input Constraints
The original reference report mentions values up to 1000 but does not explicitly state the official input constraint range. The implementation uses the standard Roman numeral range of 1-3999. This is the implementation's assumption based on standard Roman numeral conventions, not an officially verified constraint from the original question statement.

### Algorithm Explanation
1. Define values = [(1000,'M'), (900,'CM'), (500,'D'), (400,'CD'), (100,'C'), (90,'XC'), (50,'L'), (40,'XL'), (10,'X'), (9,'IX'), (5,'V'), (4,'IV'), (1,'I')]
2. For each (value, symbol): append symbol * (num // value), subtract value * count
3. Stop when num == 0

### Time Complexity: O(1)
- Maximum 15 iterations for 3999

### Space Complexity: O(1)
- Output bounded by 15 characters

### Source Code (q5_roman_numerals.py)
```python
#!/usr/bin/env python3
"""
Integer to Roman Numeral Conversion

Problem: Convert an integer to its Roman numeral representation.

Note on Input Constraints:
The original reference report mentions values up to 1000 but does not
explicitly state the official input constraint range. The implementation
uses the standard Roman numeral range of 1-3999. This is documented as
the implementation's assumption, not an officially verified constraint.
"""

import sys


def int_to_roman(num: int) -> str:
    """Convert an integer to Roman numeral."""
    values = [
        (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
        (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
        (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'),
        (1, 'I')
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


def solve():
    """Read input from stdin and output the result."""
    data = sys.stdin.read().strip().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    results = []
    for _ in range(t):
        if idx < len(data):
            num = int(data[idx])
            idx += 1
            if num < 1 or num > 3999:
                results.append("Invalid input (range 1-3999)")
            else:
                results.append(int_to_roman(num))
    sys.stdout.write('\n'.join(results))


if __name__ == "__main__":
    solve()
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

### Actual Program Output (from execution log)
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
- **Branch**: master
- **Latest Commit**: 2283541ef06b9887fdd483dc8c03a4d7fc3a1bf5

### Repository Contents
- q1_substring_removal_game.py
- q2_robot_power_equalization.py
- q3_file_transfers.py
- q4_infected_conversations.py
- q5_roman_numerals.py
- tests/test_q1.py through test_q5.py
- tests/samples/ (official sample input files)
- docs/APPROACHES.md, ASSUMPTIONS.md, REPORT_DATA.md
- evidence/execution_logs/ (actual output logs)
- README.md
- requirements.txt
- .gitignore

---

## Declaration

I hereby declare that the work submitted in this assignment is my own original work. I have not copied any code or solutions from other students or external sources. All algorithms, implementations, and documentation have been developed independently based on my understanding of the problems, using the reference report as the authoritative source for problem descriptions and input formats. The execution logs included as evidence are genuine outputs from running the programs with the sample inputs.

**Student Signature**: _________________________

**Date**: 12-12-2026

**USN**: 1GA24AI057

**Name**: Suraj S