# Problem 05 — Find Maximum

## Problem Statement

Write a program that reads a list of integers and outputs the maximum value.

## Input Format

The first line contains an integer `n` representing the number of elements.
The second line contains `n` space-separated integers.

## Output Format

A single integer representing the maximum value in the list.

## Constraints

- `1 ≤ n ≤ 1000`
- `-10^6 ≤ each element ≤ 10^6`
- Time limit: 1 second
- Memory limit: 256 MB

## Examples

### Example 1
**Input:**
```
5
3 7 2 9 4
```
**Output:**
```
9
```

### Example 2
**Input:**
```
3
-5 -2 -10
```
**Output:**
```
-2
```

### Example 3
**Input:**
```
1
42
```
**Output:**
```
42
```

## Notes

- The list will always contain at least one element.
- All elements can be negative; in that case, return the least negative value.
- When there's only one element, return that element.
