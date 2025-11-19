# Problem 13 — Longest Increasing Subsequence

## Problem Statement

Write a program that finds the length of the longest increasing subsequence (LIS) in a given array. A subsequence is a sequence that can be derived from the array by deleting some or no elements without changing the order of the remaining elements. An increasing subsequence has each element strictly greater than the previous one.

## Input Format

The first line contains an integer `n` representing the number of elements.
The second line contains `n` space-separated integers.

## Output Format

A single integer representing the length of the longest increasing subsequence.

## Constraints

- `1 ≤ n ≤ 2000`
- `-10^6 ≤ each element ≤ 10^6`
- Time limit: 2 seconds
- Memory limit: 256 MB

## Examples

### Example 1
**Input:**
```
8
10 9 2 5 3 7 101 18
```
**Output:**
```
4
```

### Example 2
**Input:**
```
6
0 1 0 3 2 3
```
**Output:**
```
4
```

### Example 3
**Input:**
```
5
5 4 3 2 1
```
**Output:**
```
1
```

## Notes

- In Example 1, one LIS is [2, 3, 7, 101] with length 4.
- In Example 2, one LIS is [0, 1, 2, 3] with length 4.
- In Example 3, the array is strictly decreasing, so LIS length is 1.
- Elements must be strictly increasing (not equal).
