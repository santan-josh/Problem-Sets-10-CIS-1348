## Problem: Hexadecimal to Binary Converter

### Description
Write a program that reads a hexadecimal number in the format 0xFF (two hex digits) and prints its 8-bit binary representation.

### Input Format
Single line containing a hexadecimal number in the format 0xFF (always two hex digits, case-insensitive)

### Output Format
Print the 8-bit binary representation as a string (exactly 8 digits with leading zeros if necessary)

### Examples

---
Input:
```
0xFF
```
Output:
```
11111111
```

---
Input:
```
0x00
```
Output:
```
00000000
```

---
Input:
```
0x10
```
Output:
```
00010000
```

---
Input:
```
0x7F
```
Output:
```
01111111
```

---
Input:
```
0xAB
```
Output:
```
10101011
```
