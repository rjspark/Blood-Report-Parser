# src/ocr/ocr.py
import pytesseract
from PIL import Image
import os
from pdf2image import convert_from_path

# ------------------- Tesseract Setup -------------------
# Update this path if Tesseract is installed elsewhere
TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

if os.path.exists(TESSERACT_PATH):
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH
else:
    raise FileNotFoundError(
        f"Tesseract not found at {TESSERACT_PATH}. "
        "Please install Tesseract OCR or update the path."
    )

# ------------------- OCR Functions -------------------

def ocr_image(image_path_or_pil):
    """
    Perform OCR on an image file or PIL Image.
    Accepts either a file path or a PIL Image object.
    Returns extracted text.
    """
    try:
        # If input is a path, open it
        if isinstance(image_path_or_pil, str):
            img = Image.open(image_path_or_pil)
        else:
            img = image_path_or_pil  # already a PIL image

        # Convert image to RGB (fixes 'PpmImageFile' issue)
        img = img.convert("RGB")

        # OCR
        text = pytesseract.image_to_string(img)
        return text
    except Exception as e:
        raise RuntimeError(f"Failed to OCR image {image_path_or_pil}: {e}")

def ocr_pdf(pdf_path):
    """
    Perform OCR on a PDF file.
    Converts each page to an image and extracts text.
    Returns concatenated text from all pages.
    """
    try:
        # Convert PDF to list of images
        images = convert_from_path(pdf_path)

        # Extract text from each page
        texts = [ocr_image(page) for page in images]

        # Combine text from all pages
        return "\n".join(texts)
    except Exception as e:
        raise RuntimeError(f"Failed to OCR PDF {pdf_path}: {e}")
