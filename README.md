# 4 × 4 Magic Square Validation Program

## Project Overview

This Python program determines whether a user-provided
4 × 4 matrix satisfies the mathematical requirements
of a normal magic square.

This project was adapted from a third-order Lo Shu
Magic Square programming assignment completed at the
University of Maryland's Robert H. Smith School of
Business and subsequently expanded to accommodate
a fourth-order magic square.

## Magic Square Requirements

- Contains exactly 16 integers.
- Each integer is between 1 and 16.
- Each integer appears exactly once.
- Each row sums to 34.
- Each column sums to 34.
- Both main diagonals sum to 34.

## Technical Skills Demonstrated

- Python programming
- Two-dimensional lists
- Nested loops
- Conditional statements
- Function-based programming
- Input and data validation
- Mathematical problem-solving

## How to Run

1. Download the `magic_square.py` file.
2. Ensure Python 3 is installed.
3. Run the Python file.
4. Enter 16 integers separated by spaces.
5. The program will display the matrix and determine
   whether it is a magic square.

## Example

**Input:**

```text
16 3 2 13 5 10 11 8 9 6 7 12 4 15 14 1
```

**Output:**

```text
The square you entered is:
16 3 2 13
5 10 11 8
9 6 7 12
4 15 14 1
This is a 4 x 4 magic square.
```

## Limitations

The program is designed specifically for fourth-order
normal magic squares and requires integer input.
Non-integer input is not currently handled.

## Reference

[Wikipedia - Magic Square](https://en.wikipedia.org/wiki/Magic_square)

