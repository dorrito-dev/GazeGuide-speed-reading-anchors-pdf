# Speed-Read PDF Converter

A lightweight Python tool to convert standard PDFs into speed-reading optimized versions by drawing vertical guide lines on the left and right margins.

## Prerequisites

Ensure you have [uv](https://github.com/astral-sh/uv) installed.

## Usage

1. Run the converter with `uv`:
   ```bash
   uv run main.py
   ```
2. You will be prompted to enter the path to the target PDF file:
   ```text
   Enter path to the target PDF [default: input.pdf]:
   ```
   * Press `Enter` to use a file named `input.pdf` in the current directory.
   * Or input the relative/absolute path to your target PDF (e.g., `path/to/book.pdf`).

3. You will be prompted to input the desired margin width in inches:
   ```text
   Enter margin width in inches [default: 1.0]:
   ```
   * Press `Enter` to use the default `1.0` inch.
   * Or input a custom size (e.g., `0.8` or `1.5`).

4. The script will save the processed PDF in the same folder as the target book with the prefix `speed_read_` (e.g., `path/to/speed_read_book.pdf`).

