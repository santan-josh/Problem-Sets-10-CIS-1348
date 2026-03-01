s = input()


h1 = s[2]
h2 = s[3]

def hex_value(ch):
    if '0' <= ch <= '9':
        return ord(ch) - ord('0')
    if 'A' <= ch <= 'F':
        return 10 + (ord(ch) - ord('A'))
    return 10 + (ord(ch) - ord('a'))


def to_binary4(x):
    bits = ""

    
    if x >= 8:
        bits = bits + "1"
        x = x - 8
    else:
        bits = bits + "0"

    if x >= 4:
        bits = bits + "1"
        x = x - 4
    else:
        bits = bits + "0"

    if x >= 2:
        bits = bits + "1"
        x = x - 2
    else:
        bits = bits + "0"

    if x >= 1:
        bits = bits + "1"
        x = x - 1
    else:
        bits = bits + "0"

    return bits

v1 = hex_value(h1)
v2 = hex_value(h2)


result = to_binary4(v1) + to_binary4(v2)

print(result)

#1 million if statements 