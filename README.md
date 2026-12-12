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

This repository contains solutions to five independent algorithmic problems implemented in Python 3. Each problem demonstrates different algorithmic techniques including direct character checking, median minimization, sweep line algorithms, linked list simulation with simultaneous operations, and greedy numeral conversion.

---

## Problems Solved

### 1. Substring Removal Game (Vowel-based) (`q1_substring_removal_game.py`)
**Algorithm**: Direct Character Check  
**Complexity**: O(n) time, O(1) space  
**Description**: Two players (Alex and Chris) alternately remove substrings with odd/even vowel counts. Alex wins iff the string contains at least one vowel.

### 2. Robot Power Equalization (Median) (`q2_robot_power_equalization.py`)
**Algorithm**: Sort + Median Minimization  
**Complexity**: O(n log n) time, O(n) space  
**Description**: Find target power level that minimizes sum of absolute differences. Optimal target is the median.

### 3. Non-Overlapping File Transfers (Minimum Schedules) (`q3_file_transfers.py`)
**Algorithm**: Sweep Line with Effective Intervals  
**Complexity**: O(n log n) time, O(n) space  
**Description**: Determine minimum schedules for file transfers where conflicts occur if intervals overlap or are within 1 unit separation.

### 4. Infected Conversations / findTime (`q4_infected_conversations.py`)
**Algorithm**: Doubly Linked List + Simultaneous Batch Processing  
**Complexity**: O(n * t) time, O(n) space  
**Description**: Simulate simultaneous termination where infected characters remove their left neighbor each second.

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
| Q1 | Direct Check | Alex wins iff string has at least one vowel |
| Q2 | Median Minimization | Median minimizes sum of absolute deviations |
| Q3 | Sweep Line | Effective intervals [start, end+1] model 1-unit separation |
| Q4 | Linked List + Batch | Simultaneous removals via doubly linked list |
| Q5 | Greedy Subtraction | Roman system is canonical for greedy approach |

---

## Complexity Analysis

| Problem | Time Complexity | Space Complexity |
|---------|----------------|------------------|
| Q1 | O(n) | O(1) |
| Q2 | O(n log n) | O(n) |
| Q3 | O(n log n) | O(n) |
| Q4 | O(n * t) | O(n) |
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
# Problem 1: Substring Removal Game (Vowel-based)
python q1_substring_removal_game.py < tests/samples/q1_input.txt

# Problem 2: Robot Power Equalization (Median)
python q2_robot_power_equalization.py < tests/samples/q2_input.txt

# Problem 3: Non-Overlapping File Transfers (Min Schedules)
python q3_file_transfers.py < tests/samples/q3_input.txt

# Problem 4: Infected Conversations (findTime)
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
- Q4 includes brute-force verification against naive simulation

All tests pass successfully.

---

## GitHub Repository

**URL**: https://github.com/surajsrinivas27/skill-programming-lab-assignment

**Contents Verified**:
- ✅ 5 Python solution files (corrected implementations)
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