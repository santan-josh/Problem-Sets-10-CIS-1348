## Problem: List Permutation Checker

### Description
Write a program that reads two lists of words and checks if one list is a permutation of the other. A list is a permutation of another list if they contain the same elements with the same frequencies, regardless of order. Print "Yes" if the first list is a permutation of the second list, otherwise print "No".

### Input Format
First line: space-separated words
Second line: space-separated words

### Output Format
Print "Yes" or "No"

### Examples

---
Input:
```
apple banana cherry
cherry apple banana
```
Output:
```
Yes
```

---
Input:
```
dog cat bird
dog cat fish
```
Output:
```
No
```

---
Input:
```
apple apple banana
apple banana banana
```
Output:
```
No
```

---
Input:
```
hello world python
python hello world
```
Output:
```
Yes
```

---
Input:
```
cat cat dog
dog cat cat
```
Output:
```
Yes
```

---
Input:
```
test
test
```
Output:
```
Yes
```
