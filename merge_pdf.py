import tkinter as tk
from tkinter import filedialog, messagebox, Listbox, MULTIPLE
import pypdf
import pypdf.errors
import os

class MergePdfApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF Merge Tool")
        self.root.geometry("500x450")
        self.root.resizable(False, False)

        self.files = []

        # File list
        tk.Label(root, text="PDF files to merge:").pack(pady=(10, 0))

        frame_list = tk.Frame(root)
        frame_list.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)

        scrollbar = tk.Scrollbar(frame_list)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.listbox = Listbox(
            frame_list,
            yscrollcommand=scrollbar.set,
            selectmode=MULTIPLE,
            height=10
        )
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.listbox.yview)

        # Buttons row
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=5)

        tk.Button(btn_frame, text="Add PDFs", command=self.add_files, width=12).pack(side=tk.LEFT, padx=3)
        tk.Button(btn_frame, text="Remove Selected", command=self.remove_selected, width=12).pack(side=tk.LEFT, padx=3)
        tk.Button(btn_frame, text="Move Up", command=self.move_up, width=8).pack(side=tk.LEFT, padx=3)
        tk.Button(btn_frame, text="Move Down", command=self.move_down, width=8).pack(side=tk.LEFT, padx=3)

        # Output path
        tk.Label(root, text="Save to:").pack(pady=(5, 0))
        path_frame = tk.Frame(root)
        path_frame.pack(pady=2)
        self.output_entry = tk.Entry(path_frame, width=48)
        self.output_entry.insert(0, "merged_output.pdf")
        self.output_entry.pack(side=tk.LEFT, padx=(0, 5))
        tk.Button(path_frame, text="Browse", command=self.browse_output).pack(side=tk.LEFT)

        # Merge button
        tk.Button(
            root,
            text="Merge PDFs",
            command=self.merge_pdfs,
            bg="#4CAF50",
            fg="white",
            width=20,
            height=2
        ).pack(pady=10)

    def add_files(self):
        new_files = filedialog.askopenfilenames(
            title="Select PDF files",
            filetypes=[("PDF files", "*.pdf")]
        )
        for f in new_files:
            if f not in self.files:
                self.files.append(f)
        self.refresh_listbox()

    def remove_selected(self):
        selected = self.listbox.curselection()
        for i in sorted(selected, reverse=True):
            del self.files[i]
        self.refresh_listbox()

    def move_up(self):
        selected = self.listbox.curselection()
        if not selected:
            return
        idx = selected[0]
        if idx <= 0:
            return
        self.files[idx], self.files[idx - 1] = self.files[idx - 1], self.files[idx]
        self.refresh_listbox()
        self.listbox.selection_set(idx - 1)

    def move_down(self):
        selected = self.listbox.curselection()
        if not selected:
            return
        idx = selected[0]
        if idx >= len(self.files) - 1:
            return
        self.files[idx], self.files[idx + 1] = self.files[idx + 1], self.files[idx]
        self.refresh_listbox()
        self.listbox.selection_set(idx + 1)

    def refresh_listbox(self):
        self.listbox.delete(0, tk.END)
        for f in self.files:
            self.listbox.insert(tk.END, os.path.basename(f))

    def browse_output(self):
        initial = self.output_entry.get().strip() or "merged_output.pdf"
        path = filedialog.asksaveasfilename(
            title="Save merged PDF as",
            defaultextension=".pdf",
            initialfile=initial,
            filetypes=[("PDF files", "*.pdf")]
        )
        if path:
            self.output_entry.delete(0, tk.END)
            self.output_entry.insert(0, path)

    def merge_pdfs(self):
        if not self.files:
            messagebox.showwarning("No files", "Please add at least one PDF file.")
            return

        output_path = self.output_entry.get().strip()
        if not output_path:
            messagebox.showwarning("No output path", "Please specify where to save the merged PDF.")
            return
        if not output_path.endswith(".pdf"):
            output_path += ".pdf"

        # Validate input files
        invalid_files = []
        for pdf_path in self.files:
            if not os.path.isfile(pdf_path):
                invalid_files.append(f"{os.path.basename(pdf_path)} (file not found)")
                continue
            if os.path.getsize(pdf_path) == 0:
                invalid_files.append(f"{os.path.basename(pdf_path)} (empty file)")
                continue
            try:
                with open(pdf_path, "rb") as f:
                    reader = pypdf.PdfReader(f)
                    if reader.pages is None or len(reader.pages) == 0:
                        invalid_files.append(f"{os.path.basename(pdf_path)} (no pages)")
            except Exception:
                invalid_files.append(f"{os.path.basename(pdf_path)} (not a valid PDF)")

        if invalid_files:
            msg = "The following files have issues:\n" + "\n".join(invalid_files)
            messagebox.showerror("Invalid files", msg)
            return

        # Check output directory
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            messagebox.showerror("Invalid path", "The output directory does not exist.")
            return

        try:
            merger = pypdf.PdfWriter()
            for pdf_path in self.files:
                merger.append(pdf_path)

            with open(output_path, "wb") as f:
                merger.write(f)
            merger.close()

            messagebox.showinfo("Done", f"Merged PDF saved to:\n{output_path}")
        except PermissionError:
            messagebox.showerror("Permission denied",
                f"Cannot write to:\n{output_path}\n\nThe file may be open in another program.")
        except pypdf.errors.PdfReadError as e:
            messagebox.showerror("Corrupted PDF",
                f"Cannot read a PDF file:\n{e}")
        except OSError as e:
            messagebox.showerror("File error",
                f"An I/O error occurred:\n{e}")
        except Exception as e:
            messagebox.showerror("Unexpected error",
                f"An unexpected error occurred:\n{e}")


if __name__ == "__main__":
    root = tk.Tk()
    app = MergePdfApp(root)
    root.mainloop()
