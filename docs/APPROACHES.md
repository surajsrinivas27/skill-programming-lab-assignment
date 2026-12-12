# Problem Approaches and Algorithms (Final Corrected)

## Q1: Substring Removal Game (Vowel-based)

### Problem Statement
Two players, Alex and Chris, play a game on a string.
- Alex can remove any substring containing an ODD number of vowels.
- Chris can remove any substring containing an EVEN number of vowels.
- Players alternate turns starting with Alex.
- The last player able to make a valid move wins.
- Alex wins if and only if the string contains at least one vowel.

### Approach
**Direct Character Check with Mathematical Proof**

1. **Count total vowels V in the string** (a, e, i, o, u, case-insensitive)
2. **Three cases:**
   - **V = 0**: Alex has no valid move (cannot find substring with odd vowel count). Chris wins.
   - **V is odd**: Alex removes the ENTIRE string in one move (odd vowel count). Alex wins immediately.
   - **V is even and V > 0**: 
     - Alex removes a substring with EXACTLY ONE vowel (odd=1).
     - Remaining vowel count = V - 1 (ODD).
     - Chris must remove an even-vowel substring.
     - After Chris's move: remaining = odd - even = ODD.
     - Alex removes the entire remaining string (odd vowel count). Alex wins.
3. **Conclusion**: Alex wins iff V > 0 (string contains at least one vowel).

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

## Q2: Robot Power Equalization (Median Minimization)

### Problem Statement
Given power levels of n robots, find a target power level such that the sum of absolute differences from this target is minimized. The optimal target is the median of the power levels.

### Approach
**Median Minimizes Sum of Absolute Deviations**

1. **Read n and array of n power levels** (NO test case count in input)
2. **Sort the array**
3. **Find median** = array[n // 2] (middle element for both odd and even n)
4. **Calculate sum of absolute differences** from median: Σ|power[i] - median|

### Why This Works
- Mathematical property: The median minimizes the L1 norm (sum of absolute deviations)
- For odd n: unique median at index n//2
- For even n: any value between the two middle elements works; using either gives same result

### Algorithm
```
1. Read all input tokens
2. n = first integer
3. powers = next n integers
4. Sort powers
5. median = powers[n // 2]
6. result = sum(abs(p - median) for p in powers)
7. Print result
```

### Complexity
- **Time:** O(n log n) for sorting
- **Space:** O(n) for array storage

---

## Q3: Non-Overlapping File Transfers (Minimum Schedules with Separation)

### Problem Statement
Given file transfer intervals, determine the minimum number of schedules required such that no two transfers in the same schedule conflict. Two transfers conflict if their intervals overlap OR are within one unit of separation (gap < 2).

### Approach
**Sweep Line with Effective Intervals [start, end+1]**

1. **Read n** (number of intervals)
2. **Skip ONE standalone parameter** at data[1] (meaning not established by report)
3. **Read n interval pairs** starting from data[2]
4. **Convert each interval [start, end] to effective interval [start, end + 1]**
   - Models the 1-unit separation requirement
   - Interval [a,b] occupies positions a through b+1
5. **Create sweep line events:**
   - (start, +1) - interval begins
   - (end + 2, -1) - interval ends (end+1 is last occupied)
6. **Sort events** by position, then by delta (-1 before +1 at same position)
7. **Sweep through events**, tracking current overlap
8. **Maximum overlap = minimum schedules needed**

### Important Note
The second integer in the input (data[1]) is a standalone parameter whose meaning is not documented in the available reference report. The reference implementation skips it (`data[2:2+2*n]`). This parameter is preserved exactly as in the reference implementation.

### Algorithm
```
1. n = data[0]
2. intervals = [(data[2+2*i], data[2+2*i+1]) for i in 0..n-1]
3. events = []
4. For each (start, end):
5.   events.append((start, +1))
6.   events.append((end + 2, -1))
7. Sort events by (position, delta)
8. current = 0, max_overlap = 0
9. For (_, delta) in events:
10.  current += delta
11.  max_overlap = max(max_overlap, current)
12. Return max_overlap
```

### Complexity
- **Time:** O(n log n) for sorting 2n events
- **Space:** O(n) for events

---

## Q4: Infected Conversations (findTime - Simultaneous Termination)

### Problem Statement
Given a string representing a conversation and an infected character, simulate a process where each second, all infected characters simultaneously terminate their left neighbor. Terminations within a second happen simultaneously. Return the number of seconds until no more terminations can occur.

### Approach
**Optimized Array-Based Linked List (O(n) target)**

1. **Initialize arrays:**
   - `prev[i]` = left neighbor index (-1 if none)
   - `nxt[i]` = right neighbor index (-1 if none)
   - `alive[i]` = whether character at index i is alive
   - `infected[i]` = whether character at index i is infected
2. **Track currently alive infected positions** in a list
3. **Each second:**
   - Collect all left neighbors of alive infected positions that are alive → `to_remove` set
   - If empty: break
   - Simultaneously remove all in `to_remove`:
     - Mark `alive[pos] = False`
     - Update `nxt[prev[pos]] = nxt[pos]` and `prev[nxt[pos]] = prev[pos]`
   - Filter `current_infected` to keep only alive positions
   - Increment seconds
4. **Return seconds**

### Why This Works
- Avoids O(n) scan per second by only checking currently infected positions
- Simultaneous removal via `to_remove` set collected before any updates
- Array-based linked list provides O(1) neighbor access and removal
- Infection status persists for original infected characters (they don't die, only their neighbors do)

### Algorithm
```
1. n = len(s)
2. prev = [i-1 for i in range(n)]
3. nxt = [i+1 if i+1<n else -1 for i in range(n)]
4. alive = [True] * n
5. infected = [c == infected_char for c in s]
6. current_infected = [i for i in range(n) if infected[i]]
7. seconds = 0
8. While True:
9.   to_remove = set()
10.  For pos in current_infected:
11.    left = prev[pos]
12.    If left != -1 and alive[left]: to_remove.add(left)
13.  If not to_remove: break
14.  For pos in to_remove:
15.    alive[pos] = False
16.    left, right = prev[pos], nxt[pos]
17.    If left != -1: nxt[left] = right
18.    If right != -1: prev[right] = left
19.  current_infected = [pos for pos in current_infected if alive[pos]]
20.  seconds += 1
21. Return seconds
```

### Complexity
- **Time:** O(n) total - each character removed at most once, each infected position checked per second until no left neighbors
- **Space:** O(n) for arrays

---

## Q5: Integer to Roman Numeral

### Problem Statement
Convert an integer to its Roman numeral representation using standard subtractive notation.

### Approach
**Greedy Value Subtraction with Predefined Mappings**

1. **Define value-symbol pairs** in descending order including subtractive combinations
2. **Repeatedly subtract largest possible value** and append corresponding symbol
3. **Continue until number becomes 0**

### Note on Input Constraints
The original reference report mentions values up to 1000 but does not explicitly state the official input constraint range. The implementation uses the standard Roman numeral range of 1-3999 (since 4000+ requires overline notation not commonly used). This is documented as the implementation's assumption, not as an officially verified constraint.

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
- **Time:** O(1) - maximum 15 iterations for 3999
- **Space:** O(1) - output bounded by 15 characters

---

## Summary Table

| Problem | Algorithm Type | Time Complexity | Space Complexity | Input Format |
|---------|---------------|-----------------|------------------|--------------|
| Q1 Vowel Game | Direct Check | O(n) | O(1) | t test cases + t strings |
| Q2 Median Min | Sort + Sum | O(n log n) | O(n) | n + n integers (no t) |
| Q3 Min Schedules | Sweep Line | O(n log n) | O(n) | n + unknown + 2n integers (no t) |
| Q4 Simultaneous | Array Linked List | O(n) | O(n) | string + infected_char (no t) |
| Q5 Roman Numerals | Greedy Subtraction | O(1) | O(1) | t test cases + t integers |