# Problem 15 — Valid Parentheses Combinations

## Problem Statement

Write a program that generates all combinations of well-formed parentheses given `n` pairs of parentheses. The output should be sorted in lexicographical order.

## Input Format

A single integer `n` representing the number of pairs of parentheses.

## Output Format

Each line contains one valid combination of parentheses, sorted in lexicographical order.

## Constraints

- `1 ≤ n ≤ 8`
- Time limit: 2 seconds
- Memory limit: 256 MB

## Examples

### Example 1
**Input:**
```
3
```
**Output:**
```
((()))
(()())
(())()
()(())
()()()
```

### Example 2
**Input:**
```
1
```
**Output:**
```
()
```

### Example 3
**Input:**
```
2
```
**Output:**
```
(())
()()
```

## Notes

- Well-formed means every opening parenthesis has a matching closing parenthesis.
- At any point, the number of closing parentheses should not exceed opening ones.
- Output must be in lexicographical (dictionary) order.
- For n=3, there are 5 valid combinations.
