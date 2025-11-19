# Problem 10 — Binary to Decimal Conversion

## Problem Statement

Write a program that converts a binary number (base 2) to its decimal (base 10) equivalent.

## Input Format

A single line containing a binary string consisting of only '0' and '1' characters.

## Output Format

A single integer representing the decimal equivalent of the binary number.

## Constraints

- `1 ≤ length of binary string ≤ 20`
- Binary string contains only characters '0' and '1'
- No leading zeros except for the number "0" itself
- Time limit: 1 second
- Memory limit: 256 MB

## Examples

### Example 1
**Input:**
```
1010
```
**Output:**
```
10
```

### Example 2
**Input:**
```
11111111
```
**Output:**
```
255
```

### Example 3
**Input:**
```
1
```
**Output:**
```
1
```

## Notes

- Binary uses base 2, with each digit representing a power of 2.
- For example: 1010₂ = 1×2³ + 0×2² + 1×2¹ + 0×2⁰ = 8 + 0 + 2 + 0 = 10₁₀
- The maximum value (20 ones) equals 2²⁰ - 1 = 1048575.
