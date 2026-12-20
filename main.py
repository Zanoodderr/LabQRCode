def unmask_bit(qrcode, row, col):
    bit = qrcode[row][col]

    if (row + col) % 2 == 0:
        bit = 1 - bit

    return str(bit)


# Read the first 76 bits in a zigzag pattern
def read_data_bits(qrcode):
    bits = []

    for right in (20, 18, 16, 14):
        if right in (20, 16):
            rows = range(20, 8, -1)
        else:
            rows = range(9, 21)

        for row in rows:
            for col in (right, right - 1):
                bits.append(unmask_bit(qrcode, row, col))

                if len(bits) == 76:
                    return "".join(bits)

    return "".join(bits)


# Decode the message in byte mode
def decode(qrcode):
    bits = read_data_bits(qrcode)

    length = int(bits[4:12], 2)
    message_bits = bits[12:12 + length * 8]

    result = []

    for i in range(0, len(message_bits), 8):
        byte = message_bits[i:i + 8]
        result.append(chr(int(byte, 2)))

    return "".join(result)


# Display the QR code in the terminal
def print_qrcode(qrcode):
    for row in qrcode:
        print("".join("██" if bit else "  " for bit in row))