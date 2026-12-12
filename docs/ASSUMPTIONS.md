# Assumptions and Design Decisions (Final Corrected)

## General Assumptions
- All problems are independent and can be solved separately
- Input format follows the reference implementation patterns from the original report
- Programs read from stdin and write to stdout
- No external dependencies beyond Python standard library
- Python 3.8+ compatibility

---

## Q1: Substring Removal Game (Vowel-based)

### Input Format
- First integer: t (number of test cases)
- Followed by t strings (one per test case)

### Assumptions
1. **Vowels**: a, e, i, o, u (both lowercase and uppercase)
2. **Winning Condition**: Alex wins if and only if the string contains at least one vowel
3. **String Content**: Any printable characters
4. **Empty String**: No vowels -> Chris wins

### Mathematical Reasoning (Corrected)
- Let V = total vowel count in string
- V = 0: Alex has no valid move → Chris wins
- V odd: Alex removes entire string (odd count) → Alex wins
- V even and > 0: 
  - Alex removes substring with exactly 1 vowel → remaining V-1 (odd)
  - Chris removes even count → remaining stays odd
  - Alex removes entire remaining string → Alex wins
- **Alex wins iff V > 0**

### Design Decisions
- Simple O(n) scan for vowels is sufficient
- No need to simulate the game - mathematical result is known
- Case-insensitive vowel detection

---

## Q2: Robot Power Equalization (Median Minimization)

### Input Format (NO test case count)
- First integer: n (number of robots)
- Next n integers: robot power levels
- Single output: minimum sum of absolute deviations

### Assumptions
1. **Power Levels**: Integers (can be negative, zero, or positive)
2. **Target**: Median of power levels (element at index n//2 after sorting)
3. **Output**: Minimum sum of absolute differences from median
4. **Even n**: Element at index n//2 works as median (either middle element)

### Design Decisions
- Sort array and use element at index n//2 as median
- This works for both odd and even n
- Sum of absolute differences computed directly
- No test case loop - single execution processes one case

---

## Q3: Non-Overlapping File Transfers (Minimum Schedules)

### Input Format (NO test case count)
- First integer: n (number of intervals)
- Second integer: UNKNOWN standalone parameter (preserved from reference implementation)
- Next 2*n integers: n interval pairs (start, end)
- Single output: minimum number of schedules

### Conflict Definition
Two intervals conflict if they overlap OR are within 1 unit separation:
- [a,b] and [c,d] conflict if NOT (b + 1 < c or d + 1 < a)
- Effective interval model: [start, end + 1]

### The Unknown Standalone Parameter
The reference implementation uses:
```
n = int(data[0])
vals = list(map(int, data[2:2 + 2*n]))
```
This explicitly skips `data[1]`. The meaning is NOT documented in the available reference report. It is preserved exactly as-is in the parsing logic.

### Design Decisions
- Sweep line with effective intervals [start, end+1]
- Events: (start, +1) and (end+2, -1)
- Sort by position, then by delta (-1 before +1 at same position)
- Maximum overlap = minimum schedules needed
- No test case count in input

---

## Q4: Infected Conversations (findTime)

### Input Format (NO test case count)
- Exactly two tokens: conversation string and infected character
- Single output: number of seconds

### Process Rules
1. Each second, ALL infected characters simultaneously terminate their LEFT neighbor
2. Terminations within a second happen simultaneously
3. Process stops when no infected character has an alive left neighbor
4. Infection status is tied to the character VALUE, not position
   - Original infected characters remain infected even as string shrinks
   - New characters don't become infected

### Simultaneous Termination Behavior
"Simultaneous" means all valid terminations in one second are collected BEFORE any removals:
- In "bbbb" with 'b' infected: all 4 are infected
- Second 1: positions 1, 2, 3 each terminate their left neighbors (0, 1, 2) simultaneously
- All three left neighbors removed, leaving position 3 → 1 second

### Design Decisions
- Array-based linked list for O(1) neighbor access and removal
- `to_remove` set collected before any updates ensures true simultaneity
- Only check currently alive infected positions each second (optimization)
- Infection status persists for original characters
- Early termination when no infected has alive left neighbor

---

## Q5: Integer to Roman Numeral

### Input Format
- First integer: t (number of test cases)
- Followed by t integers

### Assumptions
1. **Standard Roman Numerals**: I=1, V=5, X=10, L=50, C=100, D=500, M=1000
2. **Subtractive Notation**: IV=4, IX=9, XL=40, XC=90, CD=400, CM=900
3. **Input Range**: Standard 1-3999 (implementation assumption)
   - NOT officially verified from original question statement
   - Reference report mentions values up to 1000
   - 4000+ requires overline notation (not standard)

### Design Decisions
- Greedy algorithm with predefined value-symbol pairs
- Includes all subtractive combinations in descending order
- Fixed iteration count (max 15 for 3999)
- Invalid input (outside 1-3999) returns error message

---

## Testing Assumptions
- Each problem has independent test file
- Tests cover: official samples, basic cases, edge cases, boundary conditions
- Q4 includes exhaustive brute-force verification (all strings length 1-4 with chars a,b,c)
- pytest/unittest compatible structure

## Documentation Assumptions
- APPROACHES.md contains algorithm explanations for CORRECTED implementations
- REPORT_DATA.md contains data for final college report (corrected)
- Execution logs match corrected outputs
- README.md for repository overview (corrected)