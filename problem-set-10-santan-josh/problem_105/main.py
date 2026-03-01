s = input()

# Extract the two hex digits after "0x"
h1 = s[2]
h2 = s[3]

# Convert a single hex digit to its decimal value
def hex_value(ch):
    # 0–9
    if '0' <= ch <= '9':
        return ord(ch) - ord('0')

    # A–F
    if 'A' <= ch <= 'F':
        return 10 + (ord(ch) - ord('A'))

    # a–f
    return 10 + (ord(ch) - ord('a'))

# Convert the two digits
v1 = hex_value(h1)
v2 = hex_value(h2)

# Compute final decimal: first digit is 16s place
value = v1 * 16 + v2

print(value)