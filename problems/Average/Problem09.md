# Problem 09 — Anagram Detection

## Problem Statement

Write a program that determines whether two given strings are anagrams of each other. Two strings are anagrams if they contain the same characters with the same frequencies, ignoring case.

## Input Format

Two lines, each containing a string consisting of ASCII letters only.

## Output Format

Output `YES` if the strings are anagrams, or `NO` otherwise.

## Constraints

- `1 ≤ length of each string ≤ 1000`
- Strings contain only ASCII letters (a-z, A-Z)
- Comparison is case-insensitive
- Time limit: 1 second
- Memory limit: 256 MB

## Examples

### Example 1
**Input:**
```
listen
silent
```
**Output:**
```
YES
```

### Example 2
**Input:**
```
Hello
World
```
**Output:**
```
NO
```

### Example 3
**Input:**
```
The
Het
```
**Output:**
```
YES
```

## Notes

- The check is case-insensitive: "Listen" and "Silent" are anagrams.
- Strings must have the same length to be anagrams.
- Character frequencies must match exactly.
