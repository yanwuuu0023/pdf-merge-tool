from fpdf import FPDF
import os

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))


def create_pdf(filename, title, pages):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)

    for i in range(pages):
        pdf.add_page()
        pdf.set_font("Helvetica", "B", 18)
        pdf.cell(0, 12, title, ln=True, align="C")
        pdf.ln(10)
        pdf.set_font("Helvetica", "", 12)
        pdf.multi_cell(0, 8, f"This is page {i + 1} of '{title}'.")
        pdf.ln(5)
        pdf.multi_cell(0, 8, (
            "Lorem ipsum dolor sit amet, consectetur adipiscing elit. "
            "Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. "
            "Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris."
        ))

    filepath = os.path.join(OUTPUT_DIR, filename)
    pdf.output(filepath)
    print(f"  Created: {filepath}")


if __name__ == "__main__":
    print("Generating test PDF files...\n")
    create_pdf("test_file_1.pdf", "Chapter 1 - Introduction", 2)
    create_pdf("test_file_2.pdf", "Chapter 2 - Methods", 3)
    create_pdf("test_file_3.pdf", "Chapter 3 - Results", 1)
    print("\nDone. 3 test PDF files generated.")
