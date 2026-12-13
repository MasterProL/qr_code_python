# QR Code Generator

A simple Python command-line application that generates a QR code from a URL or
any text entered by the user.

The generated image is saved as `qrcode.png` using the file path configured in
`main.py`.

## Features

- Accepts URLs or custom text through the terminal
- Generates a QR code using the `qrcode` package
- Saves the result as a PNG image
- Prints the configured output path after generation

## Requirements

- Python 3
- `qrcode`
- Pillow, required by `qrcode` to create PNG images

## Installation

Clone the repository and enter the project directory:

```bash
git clone https://github.com/MasterProL/qr_code_python.git
cd qr_code_python
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install both required dependencies:

```bash
pip install qrcode
pip install pillow
```

Or install them together:

```bash
pip install qrcode pillow
```

## Usage

Run the application:

```bash
python main.py
```

Enter a URL or text when prompted:

```text
Enter the URL or text to generate QR Code: https://example.com
```

The program will generate the QR code and print the configured save location.

## Output Path

The output path is defined by `file_path` in `main.py`. The current value uses
backslashes, so update it before running the program if you want to use a
different location or are on Linux.

Linux example:

```python
file_path = "/home/your-username/Desktop/qr_code/qrcode.png"
```

Windows example:

```python
file_path = r"C:\Users\YourUsername\Desktop\qr_code\qrcode.png"
```

Make sure the selected destination directory already exists.

## Project Structure

```text
main.py     # Command-line QR code generator
README.md   # Project documentation
```