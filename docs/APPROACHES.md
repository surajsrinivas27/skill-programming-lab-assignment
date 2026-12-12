# Problem Approaches and Algorithms

## Q1: Substring Removal Game

### Problem Statement
Given a binary string, two players alternately remove a contiguous substring consisting only of '1's. The score equals the length of the removed substring. Find the maximum score the first player can achieve with optimal play.

### Approach
**Greedy Strategy with Sorting**

1. **Identify all contiguous sequences of '1's** in the string
2. **Sort the sequence lengths in descending order**
3. **First player takes sequences at even indices** (0, 2, 4, ...) since players alternate turns

### Why This Works
- Each player wants to maximize their score
- The optimal move is always to take the longest available sequence of '1's
- After sorting, the first player gets the 1st, 3rd, 5th, ... largest sequences
- This is equivalent to the greedy strategy for this type of alternating pick game

### Algorithm
```
1. Scan string to find all contiguous '1' sequences and their lengths
2. Sort lengths in descending order
3. Sum lengths at indices 0, 2, 4, ... (first player's picks)
4. Return the sum
```

### Complexity
- **Time:** O(n + k log k) where n = string length, k = number of '1' sequences
- **Space:** O(k) for storing sequence lengths

---

## Q2: Robot Power Equalization

### Problem Statement
Given power levels of n robots, in one operation we can transfer 1 unit of power from one robot to another. Find minimum operations to make all robots have equal power, or return -1 if impossible.

### Approach
**Mathematical Analysis**

1. **Check feasibility:** Total power must be divisible by n
2. **Calculate target power:** target = total_power / n
3. **Count operations:** Sum of (power_i - target) for all robots with power > target

### Why This Works
- Each operation transfers exactly 1 unit from a higher-powered robot to a lower-powered one
- The total excess power above target equals total deficit below target
- Minimum operations = total excess = total deficit
- If sum is not divisible by n, equalization is impossible

### Algorithm
```
1. Calculate total = sum(powers)
2. If total % n != 0: return -1
3. target = total // n
4. operations = sum(max(0, p - target) for p in powers)
5. Return operations
```

### Complexity
- **Time:** O(n) single pass through array
- **Space:** O(1) excluding input

---

## Q3: Non-Overlapping File Transfers

### Problem Statement
Given file transfer intervals (start time, end time), find the maximum number of non-overlapping transfers that can be scheduled.

### Approach
**Greedy Interval Scheduling (Earliest Finish Time First)**

1. **Sort intervals by end time** (ascending)
2. **Greedily select** the earliest finishing interval that doesn't overlap with previously selected
3. **Count selected intervals**

### Why This Works
- Classic interval scheduling problem
- Proof by exchange argument: any optimal solution can be transformed to the greedy solution without reducing count
- Selecting earliest finish time leaves maximum room for remaining intervals

### Algorithm
```
1. Sort intervals by end time
2. last_end = -infinity
3. count = 0
4. For each interval (start, end) in sorted order:
   If start >= last_end:
     count += 1
     last_end = end
5. Return count
```

### Complexity
- **Time:** O(n log n) for sorting
- **Space:** O(n) for storing intervals

---

## Q4: Infected Conversations (findTime)

### Problem Statement
In a network of people, infection (information) spreads through conversations. Initially some people are infected. When an infected person converses with an uninfected person at time t, the uninfected person becomes infected at time t. Find the time when all become infected, or -1 if impossible.

### Approach
**Time-Ordered Graph Propagation (BFS-like on Temporal Graph)**

1. **Sort all conversations by timestamp**
2. **Initialize infected set** with initially infected people
3. **Process conversations in chronological order**
4. **Propagate infection:** If one participant is infected and the other isn't, infect the other at that time
5. **Repeat passes** until no new infections or all infected

### Why This Works
- Infection can only spread forward in time
- Processing in time order ensures we capture the earliest possible infection time for each person
- Multiple passes handle cases where a later conversation enables infection that then affects earlier conversations (though in practice one forward pass suffices if we process correctly)

### Algorithm
```
1. Sort conversations by time
2. infected = set(initially_infected)
3. infection_time[person] = 0 for initially infected
4. max_time = 0
5. changed = True
6. While changed and not all infected:
   changed = False
   For each (time, p1, p2) in sorted conversations:
     If p1 infected and p2 not:
       infect p2 at time, max_time = max(max_time, time), changed = True
     Else if p2 infected and p1 not:
       infect p1 at time, max_time = max(max_time, time), changed = True
7. If all infected: return max_time else -1
```

### Complexity
- **Time:** O(m log m + m * passes) where m = conversations, passes ≤ n
- **Space:** O(n + m) for tracking infection status and conversations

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
- Roman numerals use a specific set of values with subtractive notation for 4, 9, 40, 90, 400, 900
- The greedy approach of always taking the largest possible value works because the value system is canonical (no better representation exists for any value)
- This is equivalent to the standard conversion algorithm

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
   count = num // value
   result += symbol * count
   num -= value * count
   If num == 0: break
4. Return result
```

### Complexity
- **Time:** O(1) - fixed number of iterations (max 15 for 3999)
- **Space:** O(1) - output string length bounded by 15 characters

---

## Summary Table

| Problem | Algorithm Type | Time Complexity | Space Complexity |
|---------|---------------|-----------------|------------------|
| Q1 Substring Removal | Greedy + Sort | O(n + k log k) | O(k) |
| Q2 Robot Power | Mathematical | O(n) | O(1) |
| Q3 File Transfers | Greedy Interval Scheduling | O(n log n) | O(n) |
| Q4 Infected Conversations | Temporal Graph BFS | O(m log m + m·p) | O(n + m) |
| Q5 Roman Numerals | Greedy Value Subtraction | O(1) | O(1) |