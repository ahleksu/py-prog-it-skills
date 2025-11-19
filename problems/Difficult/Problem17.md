# Problem 17 — Subset Sum Problem

## Problem Statement

Write a program that determines if there exists a subset of given integers that sums to a target value. The subset can be empty (sum = 0).

## Input Format

The first line contains two integers: `n` (number of elements) and `target` (target sum).
The second line contains `n` space-separated integers.

## Output Format

Output `YES` if such a subset exists, or `NO` otherwise.

## Constraints

- `1 ≤ n ≤ 100`
- `0 ≤ target ≤ 10000`
- `-100 ≤ each element ≤ 100`
- Elements can be negative, zero, or positive
- Time limit: 2 seconds
- Memory limit: 256 MB

## Examples

### Example 1
**Input:**
```
5 9
3 34 4 12 5
```
**Output:**
```
YES
```

### Example 2
**Input:**
```
3 10
1 2 3
```
**Output:**
```
NO
```

### Example 3
**Input:**
```
4 0
-5 2 3 -2
```
**Output:**
```
YES
```

## Notes

- In Example 1, subset {4, 5} sums to 9.
- In Example 2, no subset sums to 10.
- In Example 3, subsets {} (empty) or {-5, 2, 3} sum to 0.
- Each element can be used at most once.
- Negative numbers make this more challenging than classic subset sum.
