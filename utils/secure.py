from PyPDF2 import PdfReader, PdfWriter

def add_password(input_pdf, output_pdf, password):
    reader = PdfReader(input_pdf)
    writer = PdfWriter()

    # Copy all pages
    for page in reader.pages:
        writer.add_page(page)

    # Add encryption
    writer.encrypt(password)

    with open(output_pdf, "wb") as f:
        writer.write(f)

    return f"✅ Password added to {output_pdf}"
