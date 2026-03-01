## Problem: Log Level Counter

### Description
Write a program that reads log entries and counts how many entries exist for each log level. Each log entry contains a timestamp, a level indicator (WARN, ERROR, or INFO), and an 8-digit hexadecimal identifier. Print the count for each level in the order: WARN, ERROR, INFO.

### Input Format
First line: an integer n indicating the number of log entries
Next n lines: each contains a log entry in the format "YYYY-MM-DD HH:MM:SS [LEVEL] XXXXXXXX" where LEVEL is one of WARN, ERROR, or INFO, and XXXXXXXX is an 8-digit hexadecimal number

### Output Format
Print three lines showing the count for each level in this exact order: WARN, ERROR, INFO. Each line should be in the format "LEVEL count"

### Examples

---
Input:
```
5
2025-11-07 14:32:15 [INFO] a1b2c3d4
2025-11-07 14:32:16 [ERROR] e5f67890
2025-11-07 14:32:17 [INFO] 12345678
2025-11-07 14:32:18 [WARN] abcd0123
2025-11-07 14:32:19 [INFO] 9876fedc
```
Output:
```
WARN 1
ERROR 1
INFO 3
```

---
Input:
```
7
2025-11-07 10:00:00 [ERROR] 1a2b3c4d
2025-11-07 10:05:12 [ERROR] 5e6f7a8b
2025-11-07 10:10:45 [WARN] 12341234
2025-11-07 10:15:23 [INFO] abcdabcd
2025-11-07 10:20:01 [ERROR] fedcba98
2025-11-07 10:25:33 [WARN] 11111111
2025-11-07 10:30:59 [WARN] 22222222
```
Output:
```
WARN 3
ERROR 3
INFO 1
```

---
Input:
```
3
2025-11-07 08:00:00 [INFO] aaaaaaaa
2025-11-07 08:01:00 [INFO] bbbbbbbb
2025-11-07 08:02:00 [INFO] cccccccc
```
Output:
```
WARN 0
ERROR 0
INFO 3
```

---
Input:
```
6
2025-11-07 12:00:00 [WARN] f0f0f0f0
2025-11-07 12:01:00 [ERROR] 0f0f0f0f
2025-11-07 12:02:00 [WARN] a5a5a5a5
2025-11-07 12:03:00 [ERROR] 5a5a5a5a
2025-11-07 12:04:00 [WARN] 12345abc
2025-11-07 12:05:00 [ERROR] fed09812
```
Output:
```
WARN 3
ERROR 3
INFO 0
```
