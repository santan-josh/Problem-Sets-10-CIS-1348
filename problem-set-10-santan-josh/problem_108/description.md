## Problem: Symmetric Difference

### Description
Write a program that reads two lists of words and prints their symmetric difference. The symmetric difference contains words that appear in exactly one of the two lists but not in both. Each word should appear once in the output, sorted alphabetically. If the symmetric difference is empty, print "None".

### Input Format
First line: space-separated words
Second line: space-separated words

### Output Format
Print unique words that appear in exactly one of the two lists, one per line, sorted alphabetically, or "None" if the symmetric difference is empty

### Examples

---
Input:
```
apple banana carrot date eggplant
carrot date eggplant fig grape
```
Output:
```
apple
banana
fig
grape
```

---
Input:
```
red blue green yellow
purple orange pink brown
```
Output:
```
blue
brown
green
orange
pink
purple
red
yellow
```

---
Input:
```
cat dog bird fish
bird cat fish dog
```
Output:
```
None
```

---
Input:
```
apple banana apple cherry banana
banana cherry cherry date
```
Output:
```
apple
date
```

---
Input:
```
hello world
world goodbye
```
Output:
```
goodbye
hello
```
