## Problem: Extract Column from Matrix

### Description

Given a matrix of integers with n rows and m columns, extract and print all values from a specific column.

### Input Format

The first line contains three space-separated integers: n (number of rows), m (number of columns), and c (the column index to extract).

The next n lines each contain m tab-separated integers representing the matrix.

### Output Format

Print the values from column c, one value per line, in the order they appear from top to bottom.

### Examples

---
Input:
```
3 4 1
1	2	3	4
5	6	7	8
9	10	11	12
```
Output:
```
2
6
10
```

---
Input:
```
4 3 0
10	20	30
40	50	60
70	80	90
100	110	120
```
Output:
```
10
40
70
100
```

---
Input:
```
2 5 4
1	2	3	4	5
6	7	8	9	10
```
Output:
```
5
10
```

---
Input:
```
5 2 1
11	22
33	44
55	66
77	88
99	100
```
Output:
```
22
44
66
88
100
```

---
Input:
```
1 3 2
100	200	300
```
Output:
```
300
```
