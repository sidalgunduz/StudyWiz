import io
import os
import re

import fitz
import pytesseract
import streamlit as st
from PIL import Image

from src.config import TESSERACT_PATH


def configure_tesseract_path():
    if os.path.exists(TESSERACT_PATH):
        pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH


def clean_text(text):
    if not text:
        return ""

    text = text.replace("\x00", " ")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def ocr_page(page, lang="tur+eng", zoom=2):
    pix = page.get_pixmap(
        matrix=fitz.Matrix(zoom, zoom),
        alpha=False
    )

    img_bytes = pix.tobytes("png")
    image = Image.open(io.BytesIO(img_bytes))

    try:
        text = pytesseract.image_to_string(image, lang=lang)
    except Exception:
        text = pytesseract.image_to_string(image, lang="eng")

    return clean_text(text)


def extract_pdf_pages(
    uploaded_file,
    use_ocr=True,
    force_ocr=False,
    ocr_lang="tur+eng",
    ocr_threshold=80
):
    pdf_bytes = uploaded_file.read()
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")

    pages = []
    ocr_errors = []

    progress = st.progress(0)
    total_pages = len(doc)

    for page_number, page in enumerate(doc, start=1):
        normal_text = clean_text(page.get_text("text"))
        final_text = normal_text
        source_type = "Normal metin"

        should_ocr = use_ocr and (force_ocr or len(normal_text) < ocr_threshold)

        if should_ocr:
            try:
                ocr_text = ocr_page(page, lang=ocr_lang)

                if force_ocr and normal_text and ocr_text:
                    final_text = clean_text(normal_text + "\n" + ocr_text)
                    source_type = "Normal metin + OCR"

                elif len(ocr_text) > len(normal_text):
                    final_text = ocr_text
                    source_type = "OCR"

                else:
                    final_text = normal_text
                    source_type = "Normal metin"

            except Exception as e:
                ocr_errors.append(f"Sayfa {page_number}: {str(e)}")
                final_text = normal_text
                source_type = "Normal metin - OCR hata"

        if final_text:
            pages.append({
                "page": page_number,
                "text": final_text,
                "source": source_type
            })

        progress.progress(page_number / total_pages)

    progress.empty()

    return pages, len(doc), ocr_errors


def split_pages_into_chunks(pages, chunk_size=1200, overlap=200):
    chunks = []

    for page in pages:
        page_number = page["page"]
        text = page["text"]
        source = page.get("source", "Bilinmiyor")

        start = 0

        while start < len(text):
            end = start + chunk_size
            chunk_text = text[start:end].strip()

            if len(chunk_text) > 100:
                chunks.append({
                    "page": page_number,
                    "text": chunk_text,
                    "source": source
                })

            start += chunk_size - overlap

    return chunks