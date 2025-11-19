# Problem 16 — Coin Change Problem

## Problem Statement

Write a program that finds the minimum number of coins needed to make a given amount using coins of specified denominations. If it's not possible to make the amount, output -1.

## Input Format

The first line contains two integers: `n` (number of coin denominations) and `amount` (target amount).
The second line contains `n` space-separated integers representing the coin denominations.

## Output Format

A single integer representing the minimum number of coins needed, or -1 if impossible.

## Constraints

- `1 ≤ n ≤ 12`
- `1 ≤ amount ≤ 10000`
- `1 ≤ each coin denomination ≤ 100`
- Unlimited supply of each coin denomination
- Time limit: 2 seconds
- Memory limit: 256 MB

## Examples

### Example 1
**Input:**
```
3 11
1 2 5
```
**Output:**
```
3
```

### Example 2
**Input:**
```
2 3
2 5
```
**Output:**
```
-1
```

### Example 3
**Input:**
```
4 10
1 5 6 9
```
**Output:**
```
2
```

## Notes

- In Example 1, the solution is 5 + 5 + 1 = 11 (3 coins).
- In Example 2, it's impossible to make 3 using only coins of 2 and 5.
- In Example 3, the solution is 5 + 5 = 10 (2 coins).
- Each coin can be used multiple times.
