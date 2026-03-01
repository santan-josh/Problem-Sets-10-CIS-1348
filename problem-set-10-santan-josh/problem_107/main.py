line = input().strip()
parts = line.split()
n = int(parts[0])
m = int(parts[1])


row_sums = []


for _ in range(n):
    row = input().strip().split('\t')   
    total = 0

    i = 0
    while i < m:
        total += int(row[i])
        i += 1

    row_sums.append(total)

i = 0
while i < len(row_sums):
    print(row_sums[i])
    i += 1