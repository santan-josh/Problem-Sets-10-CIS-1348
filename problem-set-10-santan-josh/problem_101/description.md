## Problem: Number Visualization with Dashes and Dots

### Description

Given an integer between 1 and 99 inclusive, create a visual representation using dashes and dots where each dash represents 10 and each dot represents 1.

For example, the number 32 would be represented as three dashes (representing 30) followed by two dots (representing 2), resulting in "---..".

### Input Format

A single integer `n` where `1 <= n <= 99`.

### Output Format

A string consisting of dashes (`-`) and dots (`.`) where:
- Each dash (`-`) represents a value of 10
- Each dot (`.`) represents a value of 1
- The total value of all symbols equals the input number

The output should have all dashes first, followed by all dots.

### Examples

---
Input:
```
32
```
Output:
```
---..
```

---
Input:
```
99
```
Output:
```
---------.........
```

---
Input:
```
7
```
Output:
```
.......
```

---
Input:
```
50
```
Output:
```
-----
```

---
Input:
```
15
```
Output:
```
-.....
```
