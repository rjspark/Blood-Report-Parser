# app.py
import streamlit as st
from src.ocr.ocr import ocr_pdf, ocr_image
from src.parser.parser import parse_text
import json, tempfile, os
from PIL import Image
import pytesseract

# ------------------- Tesseract Setup -------------------
# Set this path to where Tesseract is installed on your system
TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

if os.path.exists(TESSERACT_PATH):
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH
else:
    st.error(f"Tesseract not found at {TESSERACT_PATH}. Please install it or update the path.")
    st.stop()

# ------------------- Streamlit UI -------------------
st.set_page_config(page_title="Blood Report Parser", layout="wide")
st.title("🧪 Blood Report Parser (MVP)")

# File uploader
uploaded = st.file_uploader("Upload a Blood Report (PDF or Image)", type=['pdf','png','jpg','jpeg'])

# Optional: pick from samples
sample_files = []
if os.path.exists("data/samples"):
    sample_files = os.listdir("data/samples")

choice = st.selectbox("Or pick a sample file", ["None"] + sample_files)

text, results = None, []

# ------------------- Handle uploaded file -------------------
if uploaded:
    with tempfile.NamedTemporaryFile(delete=False, suffix='.' + uploaded.name.split('.')[-1]) as tmp:
        tmp.write(uploaded.getvalue())
        tmp_path = tmp.name

    if uploaded.name.lower().endswith('.pdf'):
        st.info("🔍 Running OCR on PDF...")
        text = ocr_pdf(tmp_path)
    else:
        st.info("🔍 Running OCR on Image...")
        text = ocr_image(tmp_path)

# ------------------- Handle sample file -------------------
elif choice != "None":
    path = os.path.join("data/samples", choice)
    if path.lower().endswith(".pdf"):
        st.info(f"🔍 Running OCR on sample PDF: {choice}")
        text = ocr_pdf(path)
    else:
        st.info(f"🔍 Running OCR on sample Image: {choice}")
        text = ocr_image(path)

# ------------------- Display OCR and Parsed Results -------------------
if text:
    st.subheader("📄 OCR Extracted Text (first 500 chars)")
    st.code(text[:500])

    st.subheader("📊 Parsed Results")
    results = parse_text(text)
    if results:
        st.table(results)
        # Download JSON
        json_obj = {"results": results}
        st.download_button(
            "📥 Download JSON",
            data=json.dumps(json_obj, indent=2),
            file_name="report.json",
            mime="application/json"
        )
    else:
        st.warning("⚠️ No parameters matched. Try adjusting synonyms in parser.py")
