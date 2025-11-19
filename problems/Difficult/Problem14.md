# Problem 14 — Word Break Problem

## Problem Statement

Write a program that determines if a given string can be segmented into a sequence of one or more words from a given dictionary. The same word in the dictionary may be reused multiple times.

## Input Format

The first line contains a string `s` to be segmented.
The second line contains an integer `n` representing the number of words in the dictionary.
The next `n` lines each contain one dictionary word.

## Output Format

Output `YES` if the string can be segmented, or `NO` otherwise.

## Constraints

- `1 ≤ length(s) ≤ 300`
- `1 ≤ n ≤ 100`
- `1 ≤ length of each word ≤ 20`
- String and words contain only lowercase letters (a-z)
- Time limit: 2 seconds
- Memory limit: 256 MB

## Examples

### Example 1
**Input:**
```
leetcode
2
leet
code
```
**Output:**
```
YES
```

### Example 2
**Input:**
```
applepenapple
3
apple
pen
applepen
```
**Output:**
```
YES
```

### Example 3
**Input:**
```
catsandog
5
cats
dog
sand
and
cat
```
**Output:**
```
NO
```

## Notes

- In Example 1, "leetcode" can be segmented as "leet code".
- In Example 2, "applepenapple" can be segmented as "apple pen apple".
- In Example 3, "catsandog" cannot be segmented using the given dictionary.
- Words can be reused multiple times.
