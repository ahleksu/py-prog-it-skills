# Problem 07 — Fibonacci Sequence

## Problem Statement

Write a program that outputs the n-th Fibonacci number. The Fibonacci sequence is defined as:
- F(0) = 0
- F(1) = 1
- F(n) = F(n-1) + F(n-2) for n ≥ 2

## Input Format

A single integer `n`.

## Output Format

A single integer representing the n-th Fibonacci number.

## Constraints

- `0 ≤ n ≤ 40`
- Time limit: 1 second
- Memory limit: 256 MB

## Examples

### Example 1
**Input:**
```
10
```
**Output:**
```
55
```

### Example 2
**Input:**
```
0
```
**Output:**
```
0
```

### Example 3
**Input:**
```
15
```
**Output:**
```
610
```

## Notes

- The sequence starts: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55...
- Use an efficient iterative approach to avoid time limit issues.
- Recursive solutions without memoization will be too slow for large n.
