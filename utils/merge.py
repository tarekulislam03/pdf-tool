from pypdf import PdfWriter
from pathlib import Path

def merge_pdfs(inputs, output_path):
    merger = PdfWriter()
    for pdf in inputs:
        merger.append(str(pdf))
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    merger.write(str(output_path))
    merger.close()
