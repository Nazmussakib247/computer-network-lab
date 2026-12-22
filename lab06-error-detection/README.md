# Lab 06: Error Detection and Correction

## Aim
Implement the error detection and correction methods from the data link layer:
parity, Internet checksum, CRC and Hamming code.

## Methods
- **Even parity:** add one bit so the number of 1s is even. Detects any odd
  number of flipped bits.
- **Internet checksum:** add the data as 16 bit words with end-around carry and
  take the one's complement. The receiver adds everything including the
  checksum and should get zero after complementing.
- **CRC:** append (generator length - 1) zeros, divide by the generator using
  XOR (modulo 2 division), and append the remainder. The receiver divides the
  codeword again and the remainder must be all zeros.
- **Hamming (7,4):** 3 parity bits at positions 1, 2 and 4. The syndrome gives
  the position of a single bit error so it can be corrected.

## How to run
```
python error_detection.py
```
It runs one example of each method, including a flipped bit to show detection
and correction.

## What I learned
- Detection and correction are different: CRC only detects, Hamming can fix one
  bit.
- Working through the CRC example from the textbook in code made modulo 2
  division clear.
