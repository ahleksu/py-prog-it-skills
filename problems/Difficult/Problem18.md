# Problem 18 — Traveling Salesman Problem (Small)

## Problem Statement

Write a program that finds the minimum cost to visit all cities exactly once and return to the starting city. This is the classic Traveling Salesman Problem (TSP) for small instances.

## Input Format

The first line contains an integer `n` representing the number of cities.
The next `n` lines each contain `n` space-separated integers representing the cost matrix, where the value at position (i, j) represents the cost to travel from city i to city j.

## Output Format

A single integer representing the minimum total cost to complete the tour.

## Constraints

- `2 ≤ n ≤ 10`
- `0 ≤ cost[i][j] ≤ 1000`
- cost[i][i] = 0 (no cost to stay in same city)
- Matrix is not necessarily symmetric
- Time limit: 2 seconds
- Memory limit: 256 MB

## Examples

### Example 1
**Input:**
```
4
0 10 15 20
10 0 35 25
15 35 0 30
20 25 30 0
```
**Output:**
```
80
```

### Example 2
**Input:**
```
3
0 1 2
1 0 3
2 3 0
```
**Output:**
```
6
```

### Example 3
**Input:**
```
2
0 5
5 0
```
**Output:**
```
10
```

## Notes

- Must visit all cities exactly once and return to start.
- Start from city 0 (0-indexed).
- In Example 1, optimal tour might be 0→1→3→2→0 with cost 10+25+30+15=80.
- This is an NP-hard problem; small n allows exact solution.
