n = int(input())


tens = n // 10
ones = n % 10

result = ""


for _ in range(tens):
    result = result + "-"


for _ in range(ones):
    result = result + "."

print(result)