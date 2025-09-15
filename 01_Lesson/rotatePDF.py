from PyPDF2 import PdfReader, PdfWriter

def rotate_pdf(input_file, output_file, direction="clockwise", degrees=90):
    """
    Rotates all pages in a PDF file.
    
    Parameters:
        input_file (str): Path to the input PDF file.
        output_file (str): Path to the output rotated PDF file.
        direction (str): "clockwise" or "anticlockwise".
        degrees (int): Degrees to rotate (90, 180, 270).
    """
    if direction not in ["clockwise", "anticlockwise"]:
        raise ValueError("Direction must be 'clockwise' or 'anticlockwise'")

    # Load PDF
    reader = PdfReader(input_file)
    writer = PdfWriter()

    # Set rotation based on direction
    rotation = degrees if direction == "clockwise" else -degrees

    # Rotate each page
    for page in reader.pages:
        page.rotate(rotation)
        writer.add_page(page)

    # Save rotated PDF
    with open(output_file, "wb") as f:
        writer.write(f)

    print(f"Rotated PDF saved as: {output_file}")


# Example usage:
input_pdf = "/Users/ravinderkumar/Work/personal/Education/marksheets/02-12th-Standard-Marksheet.pdf"             # Input PDF file
output_pdf_cw = "rotated_cw.pdf"    # Rotated clockwise
output_pdf_acw = "/Users/ravinderkumar/Work/personal/Education/marksheets/02-12th-Standard-Marksheet.pdf"  # Rotated anticlockwise

# Rotate clockwise by 90 degrees
#rotate_pdf(input_pdf, output_pdf_cw, direction="clockwise", degrees=90)

# Rotate anticlockwise by 90 degrees
rotate_pdf(input_pdf, output_pdf_acw, direction="anticlockwise", degrees=90)
