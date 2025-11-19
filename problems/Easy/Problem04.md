# Problem 04 — Palindrome Check

## Problem Statement

Write a program that determines whether a given string is a palindrome. A palindrome is a string that reads the same forwards and backwards (ignoring case).

## Input Format

A single line containing a string `s` consisting of ASCII letters only.

## Output Format

Output `YES` if the string is a palindrome, or `NO` otherwise.

## Constraints

- `1 ≤ length(s) ≤ 1000`
- String contains only ASCII letters (a-z, A-Z)
- Comparison is case-insensitive
- Time limit: 1 second
- Memory limit: 256 MB

## Examples

### Example 1
**Input:**
```
racecar
```
**Output:**
```
YES
```

### Example 2
**Input:**
```
Hello
```
**Output:**
```
NO
```

### Example 3
**Input:**
```
A
```
**Output:**
```
YES
```

## Notes

- The check is case-insensitive: "Aa" is considered a palindrome.
- Single character strings are always palindromes.
- Only letters are present (no spaces or special characters).
