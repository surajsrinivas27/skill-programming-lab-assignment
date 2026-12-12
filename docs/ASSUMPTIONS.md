# Assumptions and Design Decisions (Corrected)

## General Assumptions
- All problems are independent and can be solved separately
- Input format follows standard competitive programming conventions
- Programs read from stdin and write to stdout
- No external dependencies beyond Python standard library
- Python 3.8+ compatibility

---

## Q1: Substring Removal Game (Vowel-based)

### Assumptions
1. **Input Format**: First line = number of test cases (t), followed by t lines each containing a string
2. **Vowels**: a, e, i, o, u (both lowercase and uppercase)
3. **Winning Condition**: Alex wins if and only if the string contains at least one vowel
3. **String Content**: Any printable characters, not limited to letters
4. **Empty String**: No vowels -> Chris wins

### Design Decisions
- Simple O(n) scan for vowels is sufficient
- No need to simulate the game - mathematical result is known
- Case-insensitive vowel detection

### Verified Against
- Strings with and without vowels
- Empty strings
- Mixed case strings
- Strings with multiple vowels

---

## Q2: Robot Power Equalization (Median Minimization)

### Assumptions
1. **Input Format**: t test cases, each with n followed by n integers (power levels)
2. **Power Levels**: Integers (can be negative, zero, or positive)
3. **Target**: Any integer that minimizes sum of absolute differences
4. **Output**: The minimum sum value (not the target itself)
5. **Even n**: Either middle element works as median

### Design Decisions
- Sort array and use element at index n//2 as median
- This works for both odd and even n
- Sum of absolute differences computed directly
- O(n log n) sorting is optimal for this problem

### Verified Against
- Single element arrays
- Odd and even length arrays
- Arrays with duplicates
- Arrays with negative values
- Large arrays (100 elements)

---

## Q3: Non-Overlapping File Transfers (Minimum Schedules)

### Assumptions
1. **Input Format**: t test cases, each with n followed by n pairs of (start, end)
2. **Intervals**: Start ≤ End (valid intervals)
3. **Conflict Definition**: Two intervals conflict if they overlap OR are within 1 unit separation
   - Intervals [a,b] and [c,d] conflict if NOT (b + 1 < c or d + 1 < a)
   - Equivalently: effective intervals [a, b+1] and [c, d+1] overlap
4. **Output**: Minimum number of schedules = maximum simultaneous effective intervals
5. **Second Input Value**: This IS the end time (standard interval format)

### Design Decisions
- Sweep line with effective intervals [start, end+1]
- Events: (start, +1) and (end+2, -1)
- Sort by position, then by delta (-1 before +1 at same position)
- This correctly handles the "within 1 unit" separation constraint

### Investigated Second Value
The problem statement mentions "investigate the second input value". Based on the corrected interpretation:
- First value = start time
- Second value = end time
- This is the standard interval format
- The separation constraint (1 unit) is applied during conflict checking, not by ignoring the second value

### Verified Against
- Non-overlapping intervals with proper separation
- Overlapping intervals
- Intervals exactly 1 unit apart (conflict)
- Chain of adjacent intervals
- Multiple intervals with various overlaps
- Sweep line event ordering (end before start at same position)

---

## Q4: Infected Conversations (findTime - Simultaneous Termination)

### Assumptions
1. **Input Format**: t test cases, each with a string and an infected character
2. **Process**: Each second, ALL infected characters simultaneously terminate their LEFT neighbor
3. **Simultaneity**: All termination decisions in one second happen simultaneously
   - A character removed in second k cannot terminate anyone in second k
   - Multiple infected characters can terminate their left neighbors in the same second
4. **Termination Condition**: Process stops when no infected character has a left neighbor
5. **Output**: Number of seconds elapsed
6. **Character Set**: Any characters, infection marked by specific character value

### Design Decisions
- Doubly linked list for O(1) simultaneous removals
- Batch collection of nodes to remove ensures true simultaneous behavior
- No need to simulate character-by-character within a second
- Early termination optimization when no potential terminations remain

### Simultaneous Termination Behavior
"Simultaneous termination" means all valid terminations in one second happen at the same time:
- In "aaa" with 'a' infected: positions 1 and 2 both try to terminate left neighbors (0 and 1) simultaneously
- Both 0 and 1 are removed, leaving position 2 -> 1 second total
- This is verified against brute-force simulation

### Verified Against
- Basic termination chains
- No termination cases (infected at start, single char)
- Multiple infected characters
- Simultaneous multi-termination in same second
- Brute-force verification for all strings up to length 4
- Empty string edge case

---

## Q5: Integer to Roman Numeral

### Assumptions
1. **Input Format**: t test cases, each with one integer
2. **Valid Range**: 1 to 3999 (standard Roman numerals without overline notation)
3. **Output**: Standard Roman numeral with subtractive notation
4. **Subtractive Pairs**: CM (900), CD (400), XC (90), XL (40), IX (9), IV (4)

### Design Decisions
- Greedy algorithm with predefined value-symbol pairs in descending order
- Includes all subtractive combinations
- Fixed iteration count (max 15 for 3999)
- No overline notation for 4000+ (out of standard range)

### Original Permitted Input Range
The standard Roman numeral system (without overline notation) supports 1-3999:
- M = 1000, max three M's = 3000
- CM = 900, etc.
- 3999 = MMMCMXCIX (maximum representable)
- 4000 would require IV with overline (not standard)

### Verified Against
- All subtractive cases (4, 9, 40, 90, 400, 900)
- Standard test cases (58, 1994, 3999)
- Range boundaries (1, 3999)
- Random values throughout range

---

## Testing Assumptions
- Each problem has independent test file
- Tests cover: basic cases, edge cases, boundary conditions, large inputs
- Q4 includes brute-force verification against naive simulation
- pytest/unittest compatible structure

## Documentation Assumptions
- APPROACHES.md contains algorithm explanations for CORRECTED implementations
- REPORT_DATA.md contains data for final college report (corrected)
- Execution logs in evidence/execution_logs/ match corrected outputs
- README.md for repository overview (corrected)