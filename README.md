# FreePDFMerger

A simple desktop application for merging multiple PDF files into a single document. Built with Python and a graphical user interface (GUI) for easy use.

---

## Overview

FreePDFMerger allows you to:

- Load all PDF files from a selected folder
- Choose which PDFs to include
- Arrange the merge order manually
- Combine them into a single output file

This tool is designed to be lightweight, fast, and easy to use without requiring command-line interaction.

---

## Features

- Folder-based PDF loading
- Multi-selection and ordering of files
- Move files up/down to control merge order
- Custom output file name
- Error handling for invalid inputs
- Simple GUI built with tkinter

---

## Installation

Clone the repository and install locally:

pip install -e .

---

## Usage

Run the GUI:

python scripts/pdf_merger_gui.py

---

## How It Works

1. Select a folder containing PDF files
2. Click "Load PDFs"
3. Select files from the left panel
4. Add them to the merge list
5. Adjust order using "Move Up" / "Move Down"
6. Enter an output file name
7. Click "Merge PDFs"

The merged PDF will be saved in the selected folder.

---

## Requirements

- Python ≥ 3.9
- PyPDF2

---

## Project Structure

FreePDFMerger/
├─ pyproject.toml
├─ README.md
├─ .gitignore
├─ src/
│  └─ freepdfmerger/
│     ├─ __init__.py
│     └─ pdfmerge.py
└─ scripts/
   └─ pdf_merger_gui.py

---

## Future Improvements

- Drag-and-drop file support
- File preview before merging
- Save/load merge presets
- Packaging as a standalone executable

---

## Author

Alex Evans