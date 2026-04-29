# -*- coding: utf-8 -*-
"""
Created on Wed Apr 29 14:56:59 2026

@author: alexa
"""

from pathlib import Path
from PyPDF2 import PdfMerger


def list_pdfs(folder):
    """
    Return a sorted list of PDF filenames in a folder.
    """
    folder = Path(folder)

    if not folder.exists():
        raise FileNotFoundError(f"Folder does not exist: {folder}")

    if not folder.is_dir():
        raise NotADirectoryError(f"Path is not a folder: {folder}")

    pdf_files = sorted(
        file.name for file in folder.iterdir()
        if file.is_file() and file.suffix.lower() == ".pdf"
    )

    return pdf_files


def merge_pdfs(folder, selected_files, output_name):
    """
    Merge selected PDF files from a folder into one output PDF.
    """
    folder = Path(folder)

    if not folder.exists():
        raise FileNotFoundError(f"Folder does not exist: {folder}")

    if not folder.is_dir():
        raise NotADirectoryError(f"Path is not a folder: {folder}")

    if not selected_files:
        raise ValueError("No PDF files selected.")

    if not output_name:
        raise ValueError("Please provide an output file name.")

    if not output_name.lower().endswith(".pdf"):
        output_name += ".pdf"

    output_path = folder / output_name

    merger = PdfMerger()

    try:
        for filename in selected_files:
            file_path = folder / filename

            if not file_path.exists():
                raise FileNotFoundError(f"PDF file not found: {file_path}")

            merger.append(str(file_path))

        merger.write(str(output_path))

    finally:
        merger.close()

    return output_path