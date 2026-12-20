from main import decode, read_data_bits, print_qrcode

rows = [
    "111111101110101111111",
    "100000100001101000001",
    "101110100000101011101",
    "101110101000101011101",
    "101110100100101011101",
    "100000100000101000001",
    "111111101010101111111",
    "000000000101000000000",
    "001011101001110001001",
    "010011000001111000011",
    "001100100001010011111",
    "001000011011010000010",
    "101010111101010010000",
    "000000001011001100110",
    "111111100100010100111",
    "100000101100001110000",
    "101110101010110100011",
    "101110100011100100110",
    "101110101111011010101",
    "100000100110000010010",
    "111111100111110100011",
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