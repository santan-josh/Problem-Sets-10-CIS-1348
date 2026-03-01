line = input().split()
n = int(line[0])
m = int(line[1])
c = int(line[2])


column_values = []

for _ in range(n):

    row = input().split("\t")
    column_values.append(int(row[c]))


for value in column_values:
    print(value)