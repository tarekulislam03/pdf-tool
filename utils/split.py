from PyPDF2 import PdfReader, PdfWriter
import os

def split_pdf(input_path, output_folder):
    reader = PdfReader(input_path)

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for i, page in enumerate(reader.pages):
        writer = PdfWriter()
        writer.add_page(page)
        output_path = os.path.join(output_folder, f"page_{i+1}.pdf")
        with open(output_path, "wb") as f:
            writer.write(f)

    return f"✅ Split into {len(reader.pages)} pages at {output_folder}"
