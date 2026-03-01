n = int(input())

# Read first array
line1 = input().split()
a = []
for i in range(n):
    a.append(int(line1[i]))

# Read second array
line2 = input().split()
b = []
for i in range(n):
    b.append(int(line2[i]))

# Compute sum of squared differences
total = 0
for i in range(n):
    diff = a[i] - b[i]
    total = total + (diff * diff)

print(total)