import pytesseract
from pdf2image import convert_from_path

import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text_from_pdf(pdf_path):
    poppler_path = r"C:\Users\LENOVO\Downloads\Release-25.12.0-0\poppler-25.12.0\Library\bin"

    pages = convert_from_path(
        pdf_path,
        poppler_path=poppler_path
    )

    text = ""
    for page in pages:
        text += pytesseract.image_to_string(page)

    return text
