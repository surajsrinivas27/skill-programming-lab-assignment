# Problem Approaches and Algorithms (Corrected)

## Q1: Substring Removal Game (Vowel-based)

### Problem Statement
Two players, Alex and Chris, play a game on a string.
- Alex can remove any substring containing an ODD number of vowels.
- Chris can remove any substring containing an EVEN number of vowels.
- Players alternate turns starting with Alex.
- The last player able to make a valid move wins.
- Alex wins if and only if the string contains at least one vowel.

### Approach
**Direct Character Check**

1. **Check if string contains any vowel** (a, e, i, o, u, case-insensitive)
2. **If yes**: Alex can always win by removing a single vowel (substring with odd=1 vowel)
3. **If no**: Alex cannot make any valid move (no odd-vowel substring exists), Chris wins

### Why This Works
- Alex's winning strategy: If there's at least one vowel, remove exactly that one vowel (length-1 substring with 1 vowel = odd). This leaves a string with even number of vowels (possibly zero). Chris must remove an even-vowel substring. Whatever Chris removes, the remaining string will have an odd number of vowels, allowing Alex to always respond. By induction, Alex wins.
- If no vowels exist, Alex has no valid move on the first turn and loses immediately.

### Algorithm
```
1. For each test case string s:
2.   Check if any character in s is in {a, e, i, o, u, A, E, I, O, U}
3.   If found: output "Alex"
4.   Else: output "Chris"
```

### Complexity
- **Time:** O(n) per test case where n = string length
- **Space:** O(1)

---

## Q2: Robot Power Equalization (Minimize Sum of Absolute Deviations)

### Problem Statement
Given power levels of n robots, find a target power level such that the sum of absolute differences from this target is minimized.

### Approach
**Median Minimizes Sum of Absolute Deviations**

1. **Sort the array of power levels**
2. **Find the median** (middle element for odd n, either middle element for even n)
3. **Calculate sum of absolute differences** from the median

### Why This Works
- Mathematical property: The median minimizes the sum of absolute deviations (L1 norm)
- For odd n: unique median at index n//2
- For even n: any value between the two middle elements works; using either gives same result

### Algorithm
```
1. For each test case:
2.   Read n and array of n integers
3.   Sort the array
4.   median = array[n // 2]
5.   result = sum(|x - median| for x in array)
6.   Output result
```

### Complexity
- **Time:** O(n log n) per test case for sorting
- **Space:** O(n) for storing the array

---

## Q3: Non-Overlapping File Transfers (Minimum Schedules with Separation)

### Problem Statement
Given file transfer intervals, determine the minimum number of schedules required such that no two transfers in the same schedule conflict. Two transfers conflict if their intervals overlap OR are within one unit of separation (i.e., gap < 2).

### Approach
**Sweep Line with Effective Intervals**

1. **Convert each interval [start, end] to effective interval [start, end + 1]**
   - This models the constraint that intervals need 2 units of separation
   - Interval [a,b] occupies positions a through b+1 in the effective model
2. **Create sweep line events:**
   - (start, +1) - interval begins
   - (end + 2, -1) - interval ends (since end+1 is last occupied)
3. **Sort events by position, then by delta (-1 before +1 at same position)**
4. **Sweep through events, tracking current overlap count**
5. **Maximum overlap = minimum number of schedules needed**

### Why This Works
- The effective interval [start, end+1] correctly models the constraint
- Two intervals conflict iff their effective intervals overlap
- Maximum simultaneous overlap = chromatic number of interval graph = minimum schedules
- Sweep line efficiently computes maximum overlap in O(n log n)

### Algorithm
```
1. For each interval (start, end):
2.   Add event (start, +1)
3.   Add event (end + 2, -1)
4. Sort events by (position, delta)
5. current = 0, max_overlap = 0
6. For each event (_, delta):
7.   current += delta
8.   max_overlap = max(max_overlap, current)
9. Return max_overlap
```

### Complexity
- **Time:** O(n log n) per test case for sorting events
- **Space:** O(n) for events list

---

## Q4: Infected Conversations (findTime - Simultaneous Termination)

### Problem Statement
Given a string representing a conversation and an infected character, simulate a process where:
- Each second, all infected characters simultaneously terminate their left neighbor
- Terminations happen simultaneously within each second
- Return the number of seconds until no more terminations can occur

### Approach
**Doubly Linked List with Simultaneous Batch Processing**

1. **Build doubly linked list** of characters with infection status
2. **Repeat until no changes:**
   a. Scan list to find all nodes that will be removed this second (left neighbor of infected node)
   b. If none found, break
   c. Remove all marked nodes simultaneously (update prev/next pointers)
   d. Increment second counter
3. **Return total seconds elapsed**

### Why This Works
- Linked list allows O(1) removal and pointer updates
- Batch collection of nodes to remove ensures true simultaneous behavior
- No node removed in current step can affect other removals in same step
- Process correctly models "all valid decisions happen simultaneously"

### Algorithm
```
1. Build doubly linked list from string, mark infected character nodes
2. seconds = 0
3. While True:
4.   to_remove = []
5.   For each node in list:
6.     If node.next exists and node.next.infected and not node.removed:
7.       to_remove.append(node)
8.   If to_remove empty: break
9.   For node in to_remove:
10.    Remove node from linked list (update prev/next pointers)
11.    If node is head: update head
12.   seconds += 1
13. Return seconds
```

### Complexity
- **Time:** O(n * t) where n = string length, t = seconds elapsed (t ≤ n)
- **Space:** O(n) for linked list nodes

---

## Q5: Integer to Roman Numeral

### Problem Statement
Convert an integer (1-3999) to its Roman numeral representation using standard subtractive notation.

### Approach
**Greedy Value Subtraction with Predefined Mappings**

1. **Define value-symbol pairs** in descending order including subtractive combinations
2. **Repeatedly subtract largest possible value** and append corresponding symbol
3. **Continue until number becomes 0**

### Why This Works
- Roman numerals use specific values with subtractive notation for 4, 9, 40, 90, 400, 900
- The greedy approach of always taking the largest possible value works because the Roman numeral system is canonical
- Maximum iterations = 15 (for 3999 = MMMCMXCIX)

### Value-Symbol Pairs (Descending)
```
1000: M, 900: CM, 500: D, 400: CD,
100: C, 90: XC, 50: L, 40: XL,
10: X, 9: IX, 5: V, 4: IV, 1: I
```

### Algorithm
```
1. values = [(1000,'M'), (900,'CM'), ..., (1,'I')]
2. result = ""
3. For each (value, symbol) in values:
4.   count = num // value
5.   result += symbol * count
6.   num -= value * count
7.   If num == 0: break
8. Return result
```

### Complexity
- **Time:** O(1) - fixed number of iterations (max 15 for 3999)
- **Space:** O(1) - output string length bounded by 15 characters

---

## Summary Table

| Problem | Algorithm Type | Time Complexity | Space Complexity |
|---------|---------------|-----------------|------------------|
| Q1 Vowel Game | Direct Check | O(n) | O(1) |
| Q2 Median Minimization | Sort + Sum | O(n log n) | O(n) |
| Q3 Minimum Schedules | Sweep Line | O(n log n) | O(n) |
| Q4 Simultaneous Termination | Linked List + Batch | O(n * t) | O(n) |
| Q5 Roman Numerals | Greedy Subtraction | O(1) | O(1) |