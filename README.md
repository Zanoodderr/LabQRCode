# QR Code Decoder Lab

A simple Python program that demonstrates how to decode a QR code from a binary matrix without external libraries.

## How it works

- Reads a 21 x 21 matrix (QR Code Version 1).
- Extracts the first 76 bits in a zigzag pattern.
- Removes mask 0 using `(row + col) % 2 == 0`.
- Extracts the message length and converts the data bits into characters.
- Displays the QR code in the terminal using ANSI colors and a four-module white border (quiet zone).

## How to run

Requires Python 3. No external libraries are needed.

```bash
python3 test_main.py
```

## Example output

```text
QR code size: 21x21
Encoding mode: 0100
Message length: 5
Decoded message: Hello
Test passed!
```

The example QR code can also be scanned using a smartphone camera. An ANSI-compatible terminal is required for the colored visualization.

