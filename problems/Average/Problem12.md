# Problem 12 — Longest Consecutive Sequence

## Problem Statement

Write a program that finds the length of the longest consecutive sequence in an unsorted array of integers. A consecutive sequence is a sequence of numbers where each number is exactly one more than the previous.

## Input Format

The first line contains an integer `n` representing the number of elements.
The second line contains `n` space-separated integers.

## Output Format

A single integer representing the length of the longest consecutive sequence.

## Constraints

- `1 ≤ n ≤ 10000`
- `-10^6 ≤ each element ≤ 10^6`
- Array may contain duplicates
- Time limit: 1 second
- Memory limit: 256 MB

## Examples

### Example 1
**Input:**
```
6
100 4 200 1 3 2
```
**Output:**
```
4
```

### Example 2
**Input:**
```
5
10 5 12 3 11
```
**Output:**
```
3
```

### Example 3
**Input:**
```
4
1 1 1 1
```
**Output:**
```
1
```

## Notes

- In Example 1, the consecutive sequence is [1, 2, 3, 4], which has length 4.
- In Example 2, the consecutive sequence is [10, 11, 12], which has length 3.
- Duplicates should be treated as a single occurrence.
- Order in the input doesn't matter.
