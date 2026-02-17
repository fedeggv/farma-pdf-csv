# Conversor Farmacia

A Python application to process pharmacy PDF files and convert them into structured CSV format.

## Description

This tool extracts resident medication information from pharmacy PDF documents and exports the data to CSV format with proper formatting and structure.

## Requirements

- Python 3.x
- pandas
- pdfplumber

## Installation

```bash
pip install pandas pdfplumber
```

## Usage

```bash
python main.py
```

The application will open a file dialog to select the PDF file to process. The output will be saved as `<filename>_PROCESADO.csv` in the same directory.

## Running Tests

The project includes unit tests to verify the PDF processing functionality.

### Run all tests

```bash
python3 -m unittest tests.py
```

### Run tests with verbose output

```bash
python3 -m unittest tests.py -v
```

### Test Structure

- **Test file**: `tests.py`
- **Fixtures**: Located in `fixtures/` directory
  - `input.pdf`: Sample input PDF file
  - `expected.csv`: Expected output CSV for validation
- **Output**: Tests generate `fixtures/input_PROCESADO.csv` (automatically cleaned up after test completion)

The test suite verifies that the CSV output matches the expected format and content exactly using pandas DataFrame comparison.

## Creating an Executable

To create a standalone executable that can run without Python installed:

### Install PyInstaller

```bash
pip install pyinstaller
```

### Build the Executable

```bash
pyinstaller --onefile --noconsole --name "PautaPdfCsv" --icon "assets/icon.ico" --add-data "assets/splash.png;assets" main.py
```

This will create:
- `dist/ConversorFarmacia`: The standalone executable
- `build/`: Temporary build files (can be deleted)
- `ConversorFarmacia.spec`: PyInstaller specification file (for future builds)

### Build from Spec File

If you already have a `.spec` file:

```bash
pyinstaller PautaPdfCsv.spec
```

### Options Explained

- `--onefile`: Bundles everything into a single executable
- `--windowed`: Hides the console window (for GUI applications)
- `--name`: Sets the name of the output executable

The executable will be located in the `dist/` folder and can be distributed to users who don't have Python installed.

## Project Structure

```
.
├── main.py                     # Main application logic
├── tests.py                    # Unit tests
├── fixtures/                   # Test fixtures
│   ├── input.pdf              # Sample input
│   └── expected.csv           # Expected output
├── README.md                   # This file
└── ConversorFarmacia.spec     # PyInstaller spec file
```
