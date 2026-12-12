# Skill Programming Lab Assignment

**Course**: Skill Programming Lab  
**Class**: V Semester, B.E. (AI & ML)  
**College**: Global Academy of Technology  
**Department**: Artificial Intelligence & Machine Learning  

**Student**: Suraj S  
**USN**: 1GA24AI057  
**GitHub**: [surajsrinivas27](https://github.com/surajsrinivas27)  
**Repository**: [skill-programming-lab-assignment](https://github.com/surajsrinivas27/skill-programming-lab-assignment)  
**Submission Date**: 12-12-2026  

---

## Assignment Overview

This repository contains solutions to five independent algorithmic problems implemented in Python 3. Each problem demonstrates different algorithmic techniques including greedy algorithms, mathematical analysis, interval scheduling, graph propagation, and numeral system conversion.

---

## Problems Solved

### 1. Substring Removal Game (`q1_substring_removal_game.py`)
**Algorithm**: Greedy + Sorting  
**Complexity**: O(n + k log k) time, O(k) space  
**Description**: Two players alternately remove contiguous '1's from a binary string. Find the maximum score for the first player with optimal play.

### 2. Robot Power Equalization (`q2_robot_power_equalization.py`)
**Algorithm**: Mathematical Analysis  
**Complexity**: O(n) time, O(1) space  
**Description**: Transfer power between robots to equalize all power levels. Find minimum operations or determine impossibility.

### 3. Non-Overlapping File Transfers (`q3_file_transfers.py`)
**Algorithm**: Greedy Interval Scheduling (Earliest Finish Time)  
**Complexity**: O(n log n) time, O(n) space  
**Description**: Schedule maximum number of non-overlapping file transfer intervals.

### 4. Infected Conversations / findTime (`q4_infected_conversations.py`)
**Algorithm**: Temporal Graph BFS / Time-Ordered Propagation  
**Complexity**: O(m log m + m·p) time, O(n + m) space  
**Description**: Infection spreads through timestamped conversations. Find when all people become infected.

### 5. Integer to Roman Numeral (`q5_roman_numerals.py`)
**Algorithm**: Greedy Value Subtraction  
**Complexity**: O(1) time, O(1) space  
**Description**: Convert integers (1-3999) to Roman numerals with subtractive notation.

---

## Repository Structure

```
skill-programming-lab-assignment/
│
├── q1_substring_removal_game.py      # Problem 1 solution
├── q2_robot_power_equalization.py    # Problem 2 solution
├── q3_file_transfers.py              # Problem 3 solution
├── q4_infected_conversations.py      # Problem 4 solution
├── q5_roman_numerals.py              # Problem 5 solution
│
├── tests/
│   ├── test_q1.py                    # Unit tests for Problem 1
│   ├── test_q2.py                    # Unit tests for Problem 2
│   ├── test_q3.py                    # Unit tests for Problem 3
│   ├── test_q4.py                    # Unit tests for Problem 4
│   ├── test_q5.py                    # Unit tests for Problem 5
│   └── samples/                      # Sample input files
│       ├── q1_input.txt
│       ├── q2_input.txt
│       ├── q3_input.txt
│       ├── q4_input.txt
│       └── q5_input.txt
│
├── docs/
│   ├── APPROACHES.md                 # Algorithm explanations
│   ├── ASSUMPTIONS.md                # Design decisions and assumptions
│   └── REPORT_DATA.md                # Complete report data for college submission
│
├── evidence/
│   └── execution_logs/               # Program execution outputs
│       ├── q1_output.txt
│       ├── q2_output.txt
│       ├── q3_output.txt
│       ├── q4_output.txt
│       └── q5_output.txt
│
├── README.md                         # This file
├── requirements.txt                  # Python dependencies (none)
└── .gitignore                        # Git ignore rules
```

---

## Algorithms Used

| Problem | Algorithm Type | Key Insight |
|---------|---------------|-------------|
| Q1 | Greedy + Sorting | Optimal play = pick largest sequence each turn |
| Q2 | Mathematical | Total excess = total operations needed |
| Q3 | Greedy Interval Scheduling | Earliest finish time leaves maximum room |
| Q4 | Temporal Graph BFS | Process conversations chronologically |
| Q5 | Greedy Value Subtraction | Roman system is canonical for greedy |

---

## Complexity Analysis

| Problem | Time Complexity | Space Complexity |
|---------|----------------|------------------|
| Q1 | O(n + k log k) | O(k) |
| Q2 | O(n) | O(1) |
| Q3 | O(n log n) | O(n) |
| Q4 | O(m log m + m·p) | O(n + m) |
| Q5 | O(1) | O(1) |

---

## Installation

No external dependencies required. Uses only Python standard library.

```bash
# Verify Python installation
python --version
# Python 3.8+ recommended
```

---

## Execution

### Run Individual Programs

```bash
# Problem 1: Substring Removal Game
python q1_substring_removal_game.py < tests/samples/q1_input.txt

# Problem 2: Robot Power Equalization
python q2_robot_power_equalization.py < tests/samples/q2_input.txt

# Problem 3: Non-Overlapping File Transfers
python q3_file_transfers.py < tests/samples/q3_input.txt

# Problem 4: Infected Conversations
python q4_infected_conversations.py < tests/samples/q4_input.txt

# Problem 5: Integer to Roman Numeral
python q5_roman_numerals.py < tests/samples/q5_input.txt
```

### Run Tests

```bash
# Run all tests
python tests/test_q1.py
python tests/test_q2.py
python tests/test_q3.py
python tests/test_q4.py
python tests/test_q5.py

# Or run with pytest (if installed)
pytest tests/
```

---

## Testing

Each problem has comprehensive unit tests covering:
- Basic functionality
- Edge cases (empty input, single element, boundaries)
- Normal cases
- Large inputs
- Impossible/error cases

All tests pass successfully.

---

## GitHub Repository

**URL**: https://github.com/surajsrinivas27/skill-programming-lab-assignment

**Contents Verified**:
- ✅ 5 Python solution files
- ✅ 5 test files
- ✅ Sample input files
- ✅ Documentation (APPROACHES.md, ASSUMPTIONS.md, REPORT_DATA.md)
- ✅ Execution evidence logs
- ✅ README.md
- ✅ requirements.txt
- ✅ .gitignore

---

## Report Preparation

All data needed for the college report is available in:
- `docs/REPORT_DATA.md` - Complete structured report data
- `docs/APPROACHES.md` - Algorithm explanations
- `docs/ASSUMPTIONS.md` - Design decisions
- `evidence/execution_logs/` - Actual program outputs

---

## Declaration

This work is original and independently developed. No code was copied from other students or external sources. All algorithms and implementations are based on standard computer science principles and my own understanding.

**Student**: Suraj S  
**USN**: 1GA24AI057  
**Date**: 12-12-2026