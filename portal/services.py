import pymupdf
from pathlib import Path
from django.conf import settings
import shutil

def generate_pdf_preview(pdf_path, output_dir):
    folder = Path(output_dir)
    folder.mkdir(parents=True, exist_ok=True)

    doc = pymupdf.open(pdf_path)
    
    for num, page in enumerate(doc, start=1):
        file_path = folder / f"page{num}.png"
        pix = page.get_pixmap(dpi=150)
        pix.save(file_path)

    doc.close()

def replace_pdf_preview(pdf_path, output_dir):
    temp_dir = output_dir.parent / f"{output_dir.name}_temp"

    if temp_dir.exists():
        shutil.rmtree(temp_dir)

    generate_pdf_preview(pdf_path, temp_dir)

    if output_dir.exists():
        shutil.rmtree(output_dir)
        
    temp_dir.rename(output_dir)
