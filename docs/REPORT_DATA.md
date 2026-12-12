# College Report Data - Skill Programming Lab Assignment (Corrected)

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
| 1 | Substring Removal Game (Vowel-based) | q1_substring_removal_game.py | Direct Character Check | O(n) | O(1) |
| 2 | Robot Power Equalization (Median) | q2_robot_power_equalization.py | Sort + Median Minimization | O(n log n) | O(n) |
| 3 | Non-Overlapping File Transfers (Min Schedules) | q3_file_transfers.py | Sweep Line with Effective Intervals | O(n log n) | O(n) |
| 4 | Infected Conversations (findTime) | q4_infected_conversations.py | Linked List + Simultaneous Batch | O(n * t) | O(n) |
| 5 | Integer to Roman Numeral | q5_roman_numerals.py | Greedy Value Subtraction | O(1) | O(1) |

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
The game has a simple mathematical solution: Alex wins if and only if the input string contains at least one vowel (a, e, i, o, u, case-insensitive). If the string has no vowels, Alex cannot make any valid move on the first turn and loses. If there is at least one vowel, Alex can always win by removing a single vowel character (a substring with exactly 1 vowel = odd), leaving an even number of vowels for Chris, and maintaining a winning position through induction.

### Algorithm Explanation
1. Scan the string for any vowel character
2. If found: output "Alex"
3. If not found: output "Chris"

### Time Complexity: O(n)
- Single pass through string of length n

### Space Complexity: O(1)
- Constant space for vowel set

### Source Code
```python
# q1_substring_removal_game.py
VOWELS = set('aeiouAEIOU')

def substring_removal_game(s: str) -> str:
    return "Alex" if any(c in VOWELS for c in s) else "Chris"
```

### Test Input
```
5
hello
world
rhythm
abc
xyz
```

### Expected Output
```
Alex
Alex
Chris
Alex
Chris
```

### Actual Program Output
```
Alex
Alex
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
1. Sort the array of power levels
2. Find median = array[n // 2]
3. Calculate sum of |power[i] - median| for all i
4. Return the sum

### Time Complexity: O(n log n)
- Dominated by sorting the array

### Space Complexity: O(n)
- Storage for the array

### Source Code
```python
# q2_robot_power_equalization.py
def min_operations_to_equalize(powers: list) -> int:
    powers.sort()
    median = powers[len(powers) // 2]
    return sum(abs(p - median) for p in powers)
```

### Test Input
```
4
3
1 2 3
2
1 3
5
1 2 5 8 9
4
1 2 3 4
```

### Expected Output
```
2
2
14
4
```

### Actual Program Output
```
2
2
14
4
```

### Test Status: ✅ PASSED

### Evidence Location
evidence/execution_logs/q2_output.txt

---

## Problem 3: Non-Overlapping File Transfers (Minimum Schedules)

### Problem Description
Given file transfer intervals, determine the minimum number of schedules required such that no two transfers in the same schedule conflict. Two transfers conflict if their intervals overlap OR are within one unit of separation (i.e., gap < 2).

### Approach and Logic
Model each interval [start, end] as an effective interval [start, end+1] to account for the 1-unit separation requirement. Use a sweep-line algorithm: create events at start (+1) and end+2 (-1), sort by position (with -1 before +1 at same position), and track maximum simultaneous overlap. The maximum overlap equals the minimum number of schedules needed.

### Algorithm Explanation
1. For each interval (start, end), create events: (start, +1) and (end+2, -1)
2. Sort events by position, then by delta
3. Sweep through events, maintaining current overlap count
4. Maximum overlap during sweep = answer

### Time Complexity: O(n log n)
- Sorting 2n events dominates

### Space Complexity: O(n)
- Storage for 2n events

### Source Code
```python
# q3_file_transfers.py
def min_schedules(intervals: list) -> int:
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
```

### Test Input
```
4
2
1 2
4 5
2
1 3
2 4
3
1 3
2 3
3 4
4
1 2
2 3
3 4
4 5
```

### Expected Output
```
1
2
3
3
```

### Actual Program Output
```
1
2
3
3
```

### Test Status: ✅ PASSED

### Evidence Location
evidence/execution_logs/q3_output.txt

---

## Problem 4: Infected Conversations (findTime)

### Problem Description
Given a string representing a conversation and an infected character, simulate a process where each second, all infected characters simultaneously terminate their left neighbor. Terminations within a second happen simultaneously. Return the number of seconds until no more terminations can occur.

### Approach and Logic
Use a doubly linked list to represent the string with infection status. At each second:
1. Scan the list to find all nodes that will be removed (left neighbor of an infected node)
2. If none found, stop
3. Remove all marked nodes simultaneously by updating prev/next pointers
4. Increment second counter
5. Repeat until no more removals possible

### Algorithm Explanation
1. Build doubly linked list from string, mark infected character nodes
2. While True:
   - Collect all nodes whose right neighbor is infected
   - If collection empty: break
   - Remove all collected nodes simultaneously
   - Increment seconds counter
3. Return seconds

### Time Complexity: O(n * t)
- n = string length, t = seconds elapsed (t ≤ n)

### Space Complexity: O(n)
- Doubly linked list nodes

### Source Code
```python
# q4_infected_conversations.py
class Node:
    __slots__ = ('char', 'infected', 'prev', 'next', 'removed')
    def __init__(self, char: str, infected: bool = False):
        self.char = char
        self.infected = infected
        self.prev = None
        self.next = None
        self.removed = False

def find_time(s: str, infected_char: str) -> int:
    # Build linked list
    nodes = [Node(c, c == infected_char) for c in s]
    for i in range(len(nodes)):
        if i > 0: nodes[i].prev = nodes[i-1]
        if i < len(nodes)-1: nodes[i].next = nodes[i+1]
    
    head = nodes[0]
    seconds = 0
    
    while True:
        to_remove = []
        current = head
        while current:
            if current.next and current.next.infected and not current.removed:
                to_remove.append(current)
            current = current.next
        
        if not to_remove:
            break
        
        for node in to_remove:
            node.removed = True
            if node.prev: node.prev.next = node.next
            if node.next: node.next.prev = node.prev
            if node is head: head = node.next
        
        seconds += 1
    return seconds
```

### Test Input
```
8
ab b
a a
ab a
abc c
abac c
abcde c
abc a
aaa a
```

### Expected Output
```
1
0
0
2
3
2
0
1
```

### Actual Program Output
```
1
0
0
2
3
2
0
1
```

### Test Status: ✅ PASSED

### Evidence Location
evidence/execution_logs/q4_output.txt

---

## Problem 5: Integer to Roman Numeral

### Problem Description
Convert an integer (1-3999) to its Roman numeral representation using standard subtractive notation.

### Approach and Logic
Use greedy algorithm with predefined value-symbol pairs in descending order including subtractive combinations (CM=900, CD=400, XC=90, XL=40, IX=9, IV=4). Repeatedly subtract the largest possible value and append its symbol until the number becomes 0.

### Algorithm Explanation
1. Define values = [(1000,'M'), (900,'CM'), (500,'D'), (400,'CD'), (100,'C'), (90,'XC'), (50,'L'), (40,'XL'), (10,'X'), (9,'IX'), (5,'V'), (4,'IV'), (1,'I')]
2. For each (value, symbol): append symbol * (num // value), subtract value * count
3. Stop when num == 0

### Time Complexity: O(1)
- Maximum 15 iterations for 3999

### Space Complexity: O(1)
- Output bounded by 15 characters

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