def xor(a, b):
    return ''.join('0' if a[i] == b[i] else '1' for i in range(1, len(b)))

def mod2div(dividend, divisor):
    pick, tmp = len(divisor), dividend[:len(divisor)]
    while pick < len(dividend):
        tmp = xor(tmp, divisor if tmp[0] == '1' else '0'*len(divisor)) + dividend[pick]
        pick += 1
    return xor(tmp, divisor if tmp[0] == '1' else '0'*len(divisor))

def encodeData(data, divisor):
    return data + mod2div(data + '0'*(len(divisor)-1), divisor)

# Example
data, divisor = "101010", "1101"
print("Encoded Data with CRC:", encodeData(data, divisor))
