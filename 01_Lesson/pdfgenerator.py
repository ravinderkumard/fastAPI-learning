import os
from PyPDF2 import PdfMerger

def merge_pdfs(input_folder, output_file):
    # Initialize PdfMerger
    merger = PdfMerger()

    # List all PDF files in the folder
    pdf_files = [f for f in os.listdir(input_folder) if f.endswith(".pdf")]

    # Sort files for consistent ordering (optional)
    pdf_files.sort()

    # Merge each PDF
    for pdf in pdf_files:
        pdf_path = os.path.join(input_folder, pdf)
        merger.append(pdf_path)
        print(f"Added: {pdf}")

    # Write out the merged PDF
    output_path = os.path.join(input_folder, output_file)
    merger.write(output_path)
    merger.close()

    print(f"Merged PDF saved as: {output_path}")


# Example usage:
input_folder = "/Users/ravinderkumar/Work/upskill/mtech/work"  # Change to your folder path
output_file = "/Users/ravinderkumar/Work/upskill/mtech/experience.pdf"       # Name of the output file
merge_pdfs(input_folder, output_file)
