# Quick Start Examples

## Running Individual Problems

### Problem 01 - Sum of Two Numbers
```bash
echo "5 3" | python main.py Problem01
# Output: 8
```

### Problem 02 - String Reversal
```bash
echo "hello" | python main.py Problem02
# Output: olleh
```

### Problem 03 - Count Vowels
```bash
echo "Programming" | python main.py Problem03
# Output: 3
```

### Problem 04 - Palindrome Check
```bash
echo "racecar" | python main.py Problem04
# Output: YES
```

### Problem 05 - Find Maximum
```bash
echo -e "5\n3 7 2 9 4" | python main.py Problem05
# Output: 9
```

### Problem 06 - Factorial
```bash
echo "5" | python main.py Problem06
# Output: 120
```

### Problem 07 - Fibonacci Sequence
```bash
echo "10" | python main.py Problem07
# Output: 55
```

### Problem 08 - Prime Number Check
```bash
echo "17" | python main.py Problem08
# Output: PRIME
```

### Problem 09 - Anagram Detection
```bash
echo -e "listen\nsilent" | python main.py Problem09
# Output: YES
```

### Problem 10 - Binary to Decimal
```bash
echo "1010" | python main.py Problem10
# Output: 10
```

### Problem 11 - Mode of a List
```bash
echo -e "7\n3 7 3 2 9 3 7" | python main.py Problem11
# Output: 3
```

### Problem 12 - Longest Consecutive Sequence
```bash
echo -e "6\n100 4 200 1 3 2" | python main.py Problem12
# Output: 4
```

### Problem 13 - Longest Increasing Subsequence
```bash
echo -e "8\n10 9 2 5 3 7 101 18" | python main.py Problem13
# Output: 4
```

### Problem 14 - Word Break Problem
```bash
echo -e "leetcode\n2\nleet\ncode" | python main.py Problem14
# Output: YES
```

### Problem 15 - Valid Parentheses Combinations
```bash
echo "3" | python main.py Problem15
# Output:
# ((()))
# (()())
# (())()
# ()(())
# ()()()
```

### Problem 16 - Coin Change Problem
```bash
echo -e "3 11\n1 2 5" | python main.py Problem16
# Output: 3
```

### Problem 17 - Subset Sum Problem
```bash
echo -e "5 9\n3 34 4 12 5" | python main.py Problem17
# Output: YES
```

### Problem 18 - Traveling Salesman Problem
```bash
echo -e "4\n0 10 15 20\n10 0 35 25\n15 35 0 30\n20 25 30 0" | python main.py Problem18
# Output: 80
```

---

## Running Tests

### All Tests
```bash
pytest -v
```

### Specific Problem Test
```bash
pytest tests/test_problem01.py -v
pytest tests/test_problem07.py -v
pytest tests/test_problem18.py -v
```

### Quick Test Run
```bash
bash run_tests.sh
```

### Test with Coverage (if pytest-cov installed)
```bash
pytest --cov=solutions --cov-report=html
```

---

## Using Input Files

Create an input file:
```bash
echo "5 3" > input01.txt
python main.py Problem01 < input01.txt
```

For multi-line input:
```bash
cat > input05.txt << EOF
5
3 7 2 9 4
EOF
python main.py Problem05 < input05.txt
```

---

## Direct Solution Execution

You can also run solutions directly:
```bash
echo "5 3" | python solutions/Problem01_solution.py
echo "hello" | python solutions/Problem02_solution.py
echo "10" | python solutions/Problem07_solution.py
```

---

## Testing Individual Solutions in Python

```python
from solutions.Problem01_solution import solve

# Test manually
result = solve("5 3")
print(result)  # Output: 8

# Test multiple cases
test_cases = [
    ("5 3", "8"),
    ("-10 25", "15"),
    ("0 0", "0"),
]

for input_data, expected in test_cases:
    result = solve(input_data)
    assert result == expected, f"Failed: {input_data}"
    print(f"✓ {input_data} → {result}")
```

---

## Participant Submission Format

Participants should submit files named:
```
SchoolName_Problem01.py
SchoolName_Problem02.py
...
SchoolName_Problem18.py
```

Example:
```
HarvardUniversity_Problem01.py
MITEngineering_Problem07.py
StanfordCS_Problem18.py
```

Each submission must:
1. Include a `solve(stdin_data: str) -> str` function
2. Handle stdin input when run as main
3. Use only allowed libraries
4. Follow contest constraints

---

## Debugging Tips

### Print intermediate values (remove before submission)
```python
def solve(stdin_data: str) -> str:
    data = stdin_data.strip()
    # print(f"DEBUG: data = {data}", file=sys.stderr)  # Debug only
    result = process(data)
    return str(result)
```

### Test with edge cases
```bash
# Minimum values
echo "0 0" | python main.py Problem01

# Maximum values  
echo "1000 1000" | python main.py Problem01

# Negative numbers
echo "-10 25" | python main.py Problem01
```

### Check time complexity
```python
import time

def solve(stdin_data: str) -> str:
    start = time.time()
    # ... solution ...
    elapsed = time.time() - start
    # print(f"Time: {elapsed:.4f}s", file=sys.stderr)  # Debug only
    return result
```

---

## Common Issues

### Import Error
```
Error: Could not import solutions.Problem01_solution
```
**Solution:** Make sure you're in the project root directory

### Module Not Found
```
ModuleNotFoundError: No module named 'pytest'
```
**Solution:** Install pytest: `pip install pytest` or `uv sync`

### Wrong Output Format
```
Expected: "8"
Got: "8\n"
```
**Solution:** Solution should return string without trailing newline. The print() adds it.

---

## Performance Testing

Test with large inputs:
```bash
# Generate large input
python -c "print(40)" | python main.py Problem07

# Time execution
time echo "40" | python main.py Problem07

# Check memory usage (Linux/Mac)
/usr/bin/time -v python main.py Problem07 < input.txt
```

---

Happy coding! 🚀
