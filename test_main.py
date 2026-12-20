from main import decode, read_data_bits, print_qrcode

rows = [
    "111111101011101111111",
    "100000100011001000001",
    "101110100111101011101",
    "101110101100001011101",
    "101110100010101011101",
    "100000100011001000001",
    "111111101010101111111",
    "000000000000000000000",
    "001011101110010001001",
    "010100011110111000011",
    "001011110100010011111",
    "000000011100010000010",
    "101100111100010010000",
    "000000001010000100110",
    "111111100010000100111",
    "100000101010001110000",
    "101110101100011100011",
    "101110100110100100110",
    "101110101100000010101",
    "100000100000010010010",
    "111111100110110100011",
]

qrcode = [list(map(int, row)) for row in rows]

bits = read_data_bits(qrcode)
message = decode(qrcode)

print("\nQR Code:\n")
print_qrcode(qrcode)

print(f"\nQR code size: {len(qrcode)}x{len(qrcode[0])}")
print(f"Encoding mode: {bits[:4]}")
print(f"Message length: {int(bits[4:12], 2)}")
print(f"Decoded message: {message}")

assert message == "Hello"

print("Test passed!")