import pymupdf
from pathlib import Path
import shutil
from django.conf import settings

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


def count_pages(folder_path):
    count = 0
    if folder_path.is_dir():
        for item in folder_path.iterdir():
            if item.is_file() and item.suffix == ".png":
                count +=1
    return count


def prepare_attachments(attachments, preview_folder):
    for attachment in attachments:
        folder_path = settings.PREVIEW_ROOT / preview_folder / str(attachment.id)
        attachment.page_count = count_pages(folder_path)
    return attachments