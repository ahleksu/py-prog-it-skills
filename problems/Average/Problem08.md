# Problem 08 — Prime Number Check

## Problem Statement

Write a program that determines whether a given positive integer is a prime number. A prime number is a natural number greater than 1 that has no positive divisors other than 1 and itself.

## Input Format

A single positive integer `n`.

## Output Format

Output `PRIME` if the number is prime, or `COMPOSITE` if it is not prime.

## Constraints

- `2 ≤ n ≤ 10^6`
- Time limit: 1 second
- Memory limit: 256 MB

## Examples

### Example 1
**Input:**
```
17
```
**Output:**
```
PRIME
```

### Example 2
**Input:**
```
20
```
**Output:**
```
COMPOSITE
```

### Example 3
**Input:**
```
2
```
**Output:**
```
PRIME
```

## Notes

- 2 is the smallest and only even prime number.
- 1 is not considered prime (but won't appear in input based on constraints).
- Use an efficient algorithm to check divisibility.
