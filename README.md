# IT Skills Olympics 2025 — Python Programming Category

Official judge-prepared problem set for the Python Programming Category of IT Skills Olympics 2025.

## 📋 Overview

This repository contains **18 programming problems** organized by difficulty:

- **Easy (Problems 01-06):** Fundamental Python skills, basic I/O, strings, arithmetic
- **Average (Problems 07-12):** Dynamic programming basics, algorithms, data structures
- **Difficult (Problems 13-18):** Advanced DP, backtracking, optimization, NP-hard problems

Each problem includes:
- Complete problem statement (`ProblemXX.md`)
- Sample solution using only allowed libraries
- Pytest test suite with 6+ test cases

## 🏗️ Project Structure

```
py-prog-it-skills/
├── problems/
│   ├── Easy/
│   │   ├── Problem01.md
│   │   ├── Problem02.md
│   │   └── ... (Problem01-06)
│   ├── Average/
│   │   ├── Problem07.md
│   │   └── ... (Problem07-12)
│   ├── Difficult/
│   │   ├── Problem13.md
│   │   └── ... (Problem13-18)
│
├── solutions/
│   ├── Problem01_solution.py
│   ├── Problem02_solution.py
│   └── ... (Problem01-18)
│
├── tests/
│   ├── test_problem01.py
│   ├── test_problem02.py
│   └── ... (test_problem01-18)
│
├── main.py                    # Test runner
├── run_tests.sh              # Quick test execution
├── pyproject.toml            # Project configuration
└── README.md                 # This file
```

## ⚙️ Technical Requirements

### Allowed Python Libraries
- `collections`
- `itertools`
- `sys`
- `os`

### Forbidden
- numpy, pandas, requests, matplotlib
- Any external or internet-reliant library

### Coding Rules
- ASCII-only characters
- Minimal comments
- No debugging prints
- Must run offline
- Single-file solutions
- Use standard input/output
- Filename format: `SchoolName_ProblemXX.py`

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- pytest

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd py-prog-it-skills

# Install dependencies (if using pip)
pip install pytest

# Or using uv (recommended)
uv sync
```

### Running Tests

**Run all tests:**
```bash
pytest -v
```

**Run tests for a specific problem:**
```bash
pytest tests/test_problem01.py -v
```

**Quick test run (using shell script):**
```bash
bash run_tests.sh
```

### Testing Individual Solutions

**Using main.py:**
```bash
# Run a solution with input file
python main.py Problem01 < input.txt

# Or provide input directly
echo "5 3" | python main.py Problem01
```

**Direct execution:**
```bash
# Run solution directly
echo "5 3" | python solutions/Problem01_solution.py
```

## 📚 Problem List

### Easy Problems (01-06)
1. **Sum of Two Numbers** - Basic I/O and arithmetic
2. **String Reversal** - String manipulation and slicing
3. **Count Vowels** - String processing and counting
4. **Palindrome Check** - String comparison
5. **Find Maximum** - Array processing
6. **Factorial** - Iteration and mathematics

### Average Problems (07-12)
7. **Fibonacci Sequence** - Dynamic programming introduction
8. **Prime Number Check** - Number theory and optimization
9. **Anagram Detection** - String processing and hashing
10. **Binary to Decimal** - Number systems and conversion
11. **Mode of a List** - Frequency counting
12. **Longest Consecutive Sequence** - Set operations

### Difficult Problems (13-18)
13. **Longest Increasing Subsequence** - Advanced DP
14. **Word Break Problem** - String DP
15. **Valid Parentheses Combinations** - Backtracking
16. **Coin Change Problem** - Optimization DP
17. **Subset Sum Problem** - DP with negatives
18. **Traveling Salesman (Small)** - Bitmask DP, NP-hard

## 🧪 Testing Your Solutions

Each problem has a test suite with at least 6 test cases covering:
1. Basic simple case
2. Small variation
3. Normal mid-range case
4. Edge case (minimum boundary)
5. Edge case (maximum boundary)
6. Special tricky case

All tests import the sample solution:
```python
from solutions.ProblemXX_solution import solve
```

The `solve()` function must:
- Accept `stdin_data: str` parameter
- Return result as string
- Handle all input parsing internally

## 📝 Contest Filename Convention

Participants must submit solutions named:
```
SchoolName_ProblemXX.py
```

Example: `HarvardUniversity_Problem01.py`

## 🎯 Judge Scoring

Each problem has specific scoring criteria documented in its README.md:
- Correctness (typically 60-100%)
- Efficiency (0-40% depending on problem)
- Edge case handling

## 🔧 Development

### Running Linting
```bash
# Using pytest with warnings
pytest --maxfail=1 --disable-warnings
```

### Adding New Problems

1. Create problem directory: `problems/ProblemXX/`
2. Write problem statement: `ProblemXX.md`
3. Write comprehensive README: `README.md`
4. Create solution: `solutions/ProblemXX_solution.py`
5. Create test suite: `tests/test_problemXX.py`

## 📄 License

This problem set is prepared for IT Skills Olympics 2025. All rights reserved.

## 👥 Contact

For questions about problems or judging criteria, contact the IT Skills Olympics 2025 organizing committee.

---

**Good luck to all participants! 🏆**
