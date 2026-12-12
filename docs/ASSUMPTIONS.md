# Assumptions and Design Decisions

## General Assumptions
- All problems are independent and can be solved separately
- Input format follows standard competitive programming conventions
- Programs read from stdin and write to stdout
- No external dependencies beyond Python standard library
- Python 3.8+ compatibility

---

## Q1: Substring Removal Game

### Assumptions
1. **Input Format**: First line = number of test cases (t), followed by t lines each containing a binary string
2. **String Content**: Only '0' and '1' characters
3. **String Length**: No explicit limit, but fits in memory
4. **Optimal Play**: Both players play optimally to maximize their own score
5. **Scoring**: Score equals length of removed substring of '1's

### Design Decisions
- The greedy strategy of taking the longest sequence is optimal
- Sorting sequences and taking alternate picks correctly models optimal play
- Empty string edge case returns 0

### Verified Against
- Multiple test cases including edge cases (all 0s, all 1s, alternating)
- Large input performance test (1000 '1's)

---

## Q2: Robot Power Equalization

### Assumptions
1. **Input Format**: t test cases, each with n followed by n integers (power levels)
2. **Power Levels**: Non-negative integers
3. **Operation**: Transfer exactly 1 unit from one robot to another
4. **Equalization Target**: All robots must have identical power level
5. **Impossible Case**: Return -1 if total power not divisible by n

### Design Decisions
- Minimum operations = sum of excess power above target
- This equals sum of deficits (conservation of power)
- No need to simulate individual transfers
- O(n) solution is optimal

### Verified Against
- Already equal arrays
- Impossible cases (sum not divisible by n)
- Various distributions of power

---

## Q3: Non-Overlapping File Transfers

### Assumptions
1. **Input Format**: t test cases, each with n followed by n pairs of (start, end)
2. **Intervals**: Start < End (valid intervals)
3. **Overlap Definition**: [start, end) - end time is exclusive, start can equal previous end
4. **Second Value**: Investigated and treated as end time (standard interval format)
5. **Goal**: Maximize count of non-overlapping intervals

### Design Decisions
- Classic greedy interval scheduling by earliest finish time
- Intervals with shared endpoints (end == next start) are non-overlapping
- Input order doesn't matter (sorted internally)
- Weighted version not implemented (assumed unweighted)

### Investigated Second Value
The problem statement mentions "investigate the second input value". In standard interval scheduling problems:
- First value = start time
- Second value = end time
- This is the standard interpretation for "non-overlapping intervals"

### Verified Against
- Overlapping, non-overlapping, and shared endpoint cases
- Unsorted input order
- Classic interval scheduling test cases

---

## Q4: Infected Conversations (findTime)

### Assumptions
1. **Input Format**: t test cases, each with n m k (people, conversations, initially infected), k infected IDs, m lines of time p1 p2
2. **People**: Numbered 0 to n-1
3. **Conversations**: Bidirectional, occur at specific timestamps
4. **Infection Spread**: If infected person talks to uninfected at time t, uninfected becomes infected at time t
5. **Simultaneous Infection**: Multiple people can be infected at the same timestamp
6. **Impossible**: Return -1 if not all people can be infected
7. **Output**: Time when last person gets infected (max infection time)

### Design Decisions
- Process conversations in chronological order
- Multiple passes to handle cascading infections
- Track infection time for each person
- Simultaneous infection handled naturally by time-based processing

### Simultaneous Termination Behavior
"Simultaneous termination" refers to multiple people getting infected at the exact same timestamp. The algorithm correctly:
- Records the same infection time for all people infected in the same conversation time
- The final answer is the maximum infection time across all people
- If a conversation at time t infects multiple people (e.g., one infected talks to two uninfected at same time t), all get time t

### Verified Against
- Chain infection propagation
- Multiple initially infected sources
- Impossible cases (disconnected components)
- Simultaneous infection at same timestamp
- Out-of-order conversation input

---

## Q5: Integer to Roman Numeral

### Assumptions
1. **Input Format**: t test cases, each with one integer
2. **Valid Range**: 1 to 3999 (standard Roman numerals)
3. **Output**: Standard Roman numeral with subtractive notation
4. **Invalid Input**: Numbers outside 1-3999 return error message

### Design Decisions
- Standard value-symbol mapping including subtractive combinations
- Greedy algorithm: repeatedly subtract largest possible value
- Fixed iteration count (maximum 15 for 3999)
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
- Brute-force verification not needed (algorithms are well-known)
- pytest/unittest compatible structure

## Documentation Assumptions
- APPROACHES.md contains algorithm explanations
- REPORT_DATA.md contains data for final college report
- Execution logs in evidence/execution_logs/
- README.md for repository overview