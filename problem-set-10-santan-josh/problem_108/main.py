line1 = input().strip().split()
line2 = input().strip().split()

# Build the symmetric difference list manually (no sets)
symdiff = []

# Words in line1 but not in line2
i = 0
while i < len(line1):
    w = line1[i]

    # Check if w is in line2
    found = False
    j = 0
    while j < len(line2):
        if w == line2[j]:
            found = True
        j += 1

    # If not found AND not already in symdiff, add it
    if not found:
        k = 0
        already = False
        while k < len(symdiff):
            if symdiff[k] == w:
                already = True
            k += 1
        if not already:
            symdiff.append(w)

    i += 1

# Words in line2 but not in line1
i = 0
while i < len(line2):
    w = line2[i]

    # Check if w is in line1
    found = False
    j = 0
    while j < len(line1):
        if w == line1[j]:
            found = True
        j += 1

    # If not found AND not already in symdiff, add it
    if not found:
        k = 0
        already = False
        while k < len(symdiff):
            if symdiff[k] == w:
                already = True
            k += 1
        if not already:
            symdiff.append(w)

    i += 1

# If empty, print None
if len(symdiff) == 0:
    print("None")
else:
    # Manual alphabetical bubble sort
    n = len(symdiff)
    a = 0
    while a < n - 1:
        b = 0
        while b < n - 1 - a:
            if symdiff[b] > symdiff[b + 1]:
                temp = symdiff[b]
                symdiff[b] = symdiff[b + 1]
                symdiff[b + 1] = temp
            b += 1
        a += 1

    # Print result
    i = 0
    while i < n:
        print(symdiff[i])
        i += 1