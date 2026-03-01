n = int(input())


counts = {
    "WARN": 0,
    "ERROR": 0,
    "INFO": 0
}

for _ in range(n):
    line = input()

    
    start = -1
    end = -1

    for i in range(len(line)):
        if line[i] == '[':
            start = i + 1
            break


    for j in range(start, len(line)):
        if line[j] == ']':
            end = j
            break

    level = line[start:end]

   
    if level in counts:
        counts[level] = counts[level] + 1


print("WARN " + str(counts["WARN"]))
print("ERROR " + str(counts["ERROR"]))
print("INFO " + str(counts["INFO"]))
