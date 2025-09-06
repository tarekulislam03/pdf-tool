from pathlib import Path
import fitz 

def extract_images(input_pdf, out_dir):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(str(input_pdf))
    img_count = 0
    for page_idx in range(len(doc)):
        page = doc[page_idx]
        for img in page.get_images(full=True):
            xref = img[0]
            base = doc.extract_image(xref)
            ext = base.get("ext", "png")
            data = base["image"]
            img_count += 1
            (out / f"p{page_idx+1:03d}_{img_count:03d}.{ext}").write_bytes(data)
    return img_count
