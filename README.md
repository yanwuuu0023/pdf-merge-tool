# PDF Merge Tool

A simple desktop tool for merging multiple PDF files into one. Built with Python and tkinter.

## Screenshots

![Demo](./demo.png)

## Features

- **Select multiple PDFs** via file dialog
- **Reorder files** with Move Up / Move Down buttons
- **Remove unwanted files** from the list
- **Custom output path** — choose where to save the merged PDF
- **Error handling** — shows clear error messages on failure

## Tech Stack

- **Python 3**
- **tkinter** (GUI, built-in)
- **pypdf** (PDF merging)
- **fpdf2** (test PDF generation)

## Getting Started

### 1. Install

```bash
pip install pypdf fpdf2
```

### 2. Run the app

```bash
python merge_pdf.py
```

### 3. Generate test PDFs (optional)

```bash
python generate_test_pdfs.py
```

This produces three sample PDFs (`test_file_1.pdf` through `test_file_3.pdf`) with dummy content, useful for testing the merge functionality.

## Project Structure

```
pdfMerge/
├── merge_pdf.py              ← main application (GUI)
├── generate_test_pdfs.py     ← test PDF generator (optional)
├── demo.png                  ← screenshot
├── .gitignore                ← files excluded from version control
└── requirements.txt          ← Python dependencies
```

## License

MIT

## Acknowledgments

- [pypdf](https://pypdf.readthedocs.io) — PDF manipulation library
- [fpdf2](https://pyfpdf.github.io/fpdf2/) — PDF generation for tests
