# Read lists
list1 = input().strip().split()
list2 = input().strip().split()

# Collect unique words in union
union_list = []

# Add words from list1
i = 0
while i < len(list1):
    w = list1[i]

    # Check if w already in union_list
    j = 0
    exists = False
    while j < len(union_list):
        if union_list[j] == w:
            exists = True
        j += 1

    if not exists:
        union_list.append(w)

    i += 1

# Add words from list2
i = 0
while i < len(list2):
    w = list2[i]

    # Check if w already in union_list
    j = 0
    exists = False
    while j < len(union_list):
        if union_list[j] == w:
            exists = True
        j += 1

    if not exists:
        union_list.append(w)

    i += 1


# Manual alphabetical bubble sort
n = len(union_list)
a = 0
while a < n - 1:
    b = 0
    while b < n - 1 - a:
        if union_list[b] > union_list[b + 1]:
            temp = union_list[b]
            union_list[b] = union_list[b + 1]
            union_list[b + 1] = temp
        b += 1
    a += 1

# Print output
i = 0
while i < n:
    print(union_list[i])
    i += 1