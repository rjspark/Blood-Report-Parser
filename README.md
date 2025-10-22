# 🧪 Blood Report Parser (MVP)

A Streamlit-based application that extracts key laboratory parameters from blood reports (PDFs or images) using OCR and regex-based parsing. It normalizes parameter names and units into a standard schema and outputs structured JSON data.
<img width="960" height="404" alt="image" src="https://github.com/user-attachments/assets/14c2e832-52eb-45c5-b672-5063b14cf11c" />
<img width="960" height="395" alt="image" src="https://github.com/user-attachments/assets/e6c7fea0-55ce-4f17-918f-340e9ca23b32" />


## 📋 Features

- **File Upload**: Upload PDF or image files (PNG, JPG, JPEG) of blood reports
- **Sample Selection**: Choose from pre-loaded sample files for testing
- **OCR Processing**: Automatic text extraction using Tesseract OCR
- **Parameter Extraction**: Identifies and extracts common blood parameters:
  - Hemoglobin (Hb)
  - White Blood Cell Count (WBC)
  - Platelets
  - Glucose
  - Cholesterol
  - RBC Count
  - Hematocrit (HCT)
  - HbA1c
  - LDL/HDL Cholesterol
  - Triglycerides
  - Urea
  - Creatinine
- **Unit Normalization**: Converts various unit formats to standard units (e.g., g/dL for Hemoglobin)
- **Structured Output**: Displays results in a table format
- **JSON Export**: Download extracted data as JSON file
- **Streamlit UI**: Clean, user-friendly web interface

## 🛠 Tech Stack

- **Frontend/UI**: Streamlit
- **OCR**: Tesseract OCR (via pytesseract)
- **PDF Processing**: pdf2image, pdfplumber
- **Image Processing**: Pillow (PIL), OpenCV
- **Data Processing**: Pandas
- **PDF Generation**: FPDF
- **Language**: Python 3.x

## 🚀 Installation

### Prerequisites

1. **Python 3.8+**: Ensure Python is installed on your system
2. **Tesseract OCR**: Download and install from [https://github.com/UB-Mannheim/tesseract/wiki](https://github.com/UB-Mannheim/tesseract/wiki)
   - Default installation path: `C:\Program Files\Tesseract-OCR\tesseract.exe`
   - Update the path in `app.py` and `src/ocr/ocr.py` if installed elsewhere

### Setup Steps

1. **Clone or Download the Repository**
   ```bash
   git clone <repository-url>
   cd blood-parser-mvp
   ```

2. **Create Virtual Environment** (Recommended)
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify Tesseract Installation**
   - Ensure Tesseract executable is accessible at the configured path
   - Test OCR functionality with a sample image

## 📖 Usage

### Running the Application

1. **Activate Virtual Environment** (if created)
   ```bash
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

2. **Start Streamlit App**
   ```bash
   streamlit run app.py
   ```

3. **Access the App**
   - Open your browser and navigate to `http://localhost:8501`

### Using the Application

1. **Upload a File**: Click "Browse files" and select a PDF or image of a blood report
2. **Or Select Sample**: Choose from available sample files in the dropdown
3. **View Results**:
   - OCR text preview (first 500 characters)
   - Extracted parameters table
   - Download JSON button for structured data

### Supported Parameters and Units

The parser recognizes various synonyms and normalizes units:

| Parameter | Synonyms | Standard Unit |
|-----------|----------|---------------|
| Hemoglobin | Hb, Hgb, Haemoglobin | g/dL |
| WBC | TLC, Total Leucocyte Count | /µL |
| Platelets | PLT | /µL |
| Glucose | Blood Sugar, FBS, RBS | mg/dL |
| Cholesterol | Total Cholesterol | mg/dL |
| RBC | Red Blood Cell Count | million/µL |
| Hematocrit | HCT, PCV | % |
| HbA1c | Glycated Hemoglobin | % |
| LDL | LDL Cholesterol | mg/dL |
| HDL | HDL Cholesterol | mg/dL |
| Triglycerides | Trigs | mg/dL |
| Urea | Blood Urea | mg/dL |
| Creatinine | Serum Creatinine | mg/dL |

## 📁 Project Structure

```
blood-parser-mvp/
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── Blood report extraction.docx # Project documentation/notes
├── data/
│   ├── samples/                # Sample blood report files
│   └── temp_images/            # Temporary image storage
├── dataset/                    # Additional dataset files
└── src/
    ├── utils.py                # Utility functions (JSON saving, unit conversion)
    ├── ocr/
    │   └── ocr.py              # OCR processing functions
    └── parser/
        └── parser.py           # Text parsing and parameter extraction
```

## 🔧 Configuration

### Tesseract Path

Update the `TESSERACT_PATH` variable in both `app.py` and `src/ocr/ocr.py` if Tesseract is installed in a different location:

```python
TESSERACT_PATH = r"C:\Path\To\Tesseract\tesseract.exe"
```

### Adding New Parameters

To add support for additional blood parameters:

1. **Update Synonyms**: Add regex patterns in `src/parser/parser.py`
2. **Add Unit Conversion**: Update `convert_unit()` function in `src/utils.py`

## 🧪 Testing

### Sample Files

The `data/samples/` directory contains sample blood report files for testing. These include various formats from different labs.

### Expected Output

For a valid blood report, the application should:
- Extract text via OCR
- Identify parameters using regex matching
- Normalize units
- Display results in a table
- Allow JSON download

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit changes (`git commit -am 'Add new feature'`)
4. Push to branch (`git push origin feature/new-feature`)
5. Create a Pull Request

### Areas for Improvement

- Add machine learning-based NER for better parameter detection
- Support for additional languages (Hindi, regional languages)
- Integration with FHIR standards
- Batch processing capabilities
- Confidence scores for extracted values

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📞 Support

For issues or questions:
- Check the troubleshooting section below
- Open an issue on GitHub
- Review the code comments for implementation details

## 🔍 Troubleshooting

### Common Issues

1. **Tesseract Not Found**
   - Verify Tesseract installation
   - Check the path in configuration files
   - Ensure Tesseract is added to system PATH

2. **OCR Quality Issues**
   - Ensure high-quality, clear images/PDFs
   - Check image resolution (recommended: 300 DPI+)
   - Verify text is not rotated or skewed

3. **No Parameters Extracted**
   - Check OCR text output for readable content
   - Verify parameter names match defined synonyms
   - Review regex patterns in `parser.py`

4. **Unit Conversion Errors**
   - Check unit formats in input reports
   - Add new unit conversions in `utils.py` if needed

### Performance Tips

- Use high-resolution scans for better OCR accuracy
- Process one file at a time for optimal performance
- Clear temporary files regularly

---

**Note**: This is an MVP (Minimum Viable Product) implementation. For production use, consider additional validation, error handling, and security measures.
