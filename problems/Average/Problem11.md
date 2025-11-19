# Problem 11 — Mode of a List

## Problem Statement

Write a program that finds the mode (most frequently occurring element) in a list of integers. If there are multiple modes, output the smallest one.

## Input Format

The first line contains an integer `n` representing the number of elements.
The second line contains `n` space-separated integers.

## Output Format

A single integer representing the mode of the list (smallest if multiple exist).

## Constraints

- `1 ≤ n ≤ 1000`
- `-10^6 ≤ each element ≤ 10^6`
- At least one mode always exists
- Time limit: 1 second
- Memory limit: 256 MB

## Examples

### Example 1
**Input:**
```
7
3 7 3 2 9 3 7
```
**Output:**
```
3
```

### Example 2
**Input:**
```
5
1 2 3 4 5
```
**Output:**
```
1
```

### Example 3
**Input:**
```
6
5 5 3 3 7 7
```
**Output:**
```
3
```

## Notes

- Mode is the value that appears most frequently.
- If all elements appear with the same frequency, return the smallest.
- If multiple elements tie for highest frequency, return the smallest.
