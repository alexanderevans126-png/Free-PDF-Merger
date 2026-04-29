# -*- coding: utf-8 -*-
"""
Created on Wed Apr 29 15:07:24 2026

@author: alexa
"""

import tkinter as tk
from tkinter import filedialog, messagebox

from freepdfmerger.pdfmerge import list_pdfs, merge_pdfs


class PDFMergerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF Merger")
        self.root.geometry("900x550")

        tk.Label(root, text="Folder Path:").pack(anchor="w", padx=10, pady=(10, 0))

        folder_frame = tk.Frame(root)
        folder_frame.pack(fill="x", padx=10)

        self.folder_var = tk.StringVar()

        tk.Entry(folder_frame, textvariable=self.folder_var, width=90).pack(
            side="left", fill="x", expand=True
        )

        tk.Button(folder_frame, text="Browse", command=self.browse_folder).pack(
            side="left", padx=5
        )

        tk.Button(folder_frame, text="Load PDFs", command=self.load_pdfs).pack(
            side="left"
        )

        main_frame = tk.Frame(root)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        left_frame = tk.Frame(main_frame)
        left_frame.pack(side="left", fill="both", expand=True)

        tk.Label(left_frame, text="Available PDFs").pack(anchor="w")

        self.available_listbox = tk.Listbox(left_frame, selectmode=tk.EXTENDED)
        self.available_listbox.pack(fill="both", expand=True)

        middle_frame = tk.Frame(main_frame)
        middle_frame.pack(side="left", padx=10, pady=20)

        tk.Button(
            middle_frame,
            text="Add →",
            width=12,
            command=self.add_selected,
        ).pack(pady=5)

        tk.Button(
            middle_frame,
            text="← Remove",
            width=12,
            command=self.remove_selected,
        ).pack(pady=5)

        tk.Button(
            middle_frame,
            text="Move Up",
            width=12,
            command=self.move_up,
        ).pack(pady=20)

        tk.Button(
            middle_frame,
            text="Move Down",
            width=12,
            command=self.move_down,
        ).pack(pady=5)

        right_frame = tk.Frame(main_frame)
        right_frame.pack(side="left", fill="both", expand=True)

        tk.Label(right_frame, text="Selected PDFs (merge order)").pack(anchor="w")

        self.selected_listbox = tk.Listbox(right_frame, selectmode=tk.EXTENDED)
        self.selected_listbox.pack(fill="both", expand=True)

        bottom_frame = tk.Frame(root)
        bottom_frame.pack(fill="x", padx=10, pady=10)

        tk.Label(bottom_frame, text="Output File Name:").pack(anchor="w")

        self.output_var = tk.StringVar(value="Merged_Output.pdf")

        tk.Entry(bottom_frame, textvariable=self.output_var, width=50).pack(
            fill="x", pady=(0, 10)
        )

        tk.Button(
            bottom_frame,
            text="Merge PDFs",
            height=2,
            command=self.merge_selected_pdfs,
        ).pack()

    def browse_folder(self):
        folder = filedialog.askdirectory()

        if folder:
            self.folder_var.set(folder)
            self.load_pdfs()

    def load_pdfs(self):
        folder = self.folder_var.get().strip()

        try:
            pdf_files = list_pdfs(folder)

            self.available_listbox.delete(0, tk.END)
            self.selected_listbox.delete(0, tk.END)

            if not pdf_files:
                messagebox.showinfo(
                    "No PDFs Found",
                    "No PDF files were found in that folder.",
                )
                return

            for file in pdf_files:
                self.available_listbox.insert(tk.END, file)

        except Exception as error:
            messagebox.showerror("Error", str(error))

    def add_selected(self):
        selected_indices = self.available_listbox.curselection()
        already_added = self.selected_listbox.get(0, tk.END)

        for index in selected_indices:
            filename = self.available_listbox.get(index)

            if filename not in already_added:
                self.selected_listbox.insert(tk.END, filename)

    def remove_selected(self):
        selected_indices = list(self.selected_listbox.curselection())
        selected_indices.reverse()

        for index in selected_indices:
            self.selected_listbox.delete(index)

    def move_up(self):
        selected_indices = self.selected_listbox.curselection()

        if not selected_indices:
            return

        for index in selected_indices:
            if index == 0:
                continue

            text = self.selected_listbox.get(index)
            self.selected_listbox.delete(index)
            self.selected_listbox.insert(index - 1, text)
            self.selected_listbox.selection_set(index - 1)

    def move_down(self):
        selected_indices = list(self.selected_listbox.curselection())

        if not selected_indices:
            return

        for index in reversed(selected_indices):
            if index == self.selected_listbox.size() - 1:
                continue

            text = self.selected_listbox.get(index)
            self.selected_listbox.delete(index)
            self.selected_listbox.insert(index + 1, text)
            self.selected_listbox.selection_set(index + 1)

    def merge_selected_pdfs(self):
        folder = self.folder_var.get().strip()
        output_name = self.output_var.get().strip()
        selected_files = list(self.selected_listbox.get(0, tk.END))

        try:
            output_path = merge_pdfs(
                folder=folder,
                selected_files=selected_files,
                output_name=output_name,
            )

            messagebox.showinfo(
                "Success",
                f"Merged PDF created:\n{output_path}",
            )

        except Exception as error:
            messagebox.showerror("Merge Error", str(error))


if __name__ == "__main__":
    root = tk.Tk()
    app = PDFMergerGUI(root)
    root.mainloop()