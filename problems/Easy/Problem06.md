# Problem 06 — Factorial

## Problem Statement

Write a program that calculates the factorial of a given non-negative integer `n`. The factorial of `n` (denoted as `n!`) is the product of all positive integers less than or equal to `n`.

## Input Format

A single integer `n`.

## Output Format

A single integer representing `n!` (the factorial of `n`).

## Constraints

- `0 ≤ n ≤ 20`
- Time limit: 1 second
- Memory limit: 256 MB

## Examples

### Example 1
**Input:**
```
5
```
**Output:**
```
120
```

### Example 2
**Input:**
```
0
```
**Output:**
```
1
```

### Example 3
**Input:**
```
10
```
**Output:**
```
3628800
```

## Notes

- By definition, `0! = 1`.
- `1! = 1`.
- For `n ≥ 2`, `n! = n × (n-1) × ... × 2 × 1`.
- The maximum value `20!` equals `2432902008176640000`.
