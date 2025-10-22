# src/parser/parser.py
import re
from src.utils import convert_unit

# Synonyms mapping: regex → standardized parameter name
synonyms = {
    r'\b(hb%|hb|hgb|hemoglobin|haemoglobin)\b': 'Hemoglobin',
    r'\b(wbc|tlc|total leucocyte count|total wbc)\b': 'WBC',
    r'\b(platelet|plt|platelets)\b': 'Platelets',
    r'\b(glucose|blood sugar|fasting sugar|fbs|rbs)\b': 'Glucose',
    r'\b(cholesterol|total cholesterol)\b': 'Cholesterol',
    r'\b(rbc|red blood cell count)\b': 'RBC',
    r'\b(hct|hematocrit|pcv)\b': 'Hematocrit',
    r'\b(hba1c|glycated hemoglobin)\b': 'HbA1c',
    r'\b(ldl|ldl cholesterol|ldl-c)\b': 'LDL',
    r'\b(hdl|hdl cholesterol|hdl-c)\b': 'HDL',
    r'\b(triglycerides|trigs)\b': 'Triglycerides',
    r'\b(urea|blood urea)\b': 'Urea',
    r'\b(creatinine|serum creatinine)\b': 'Creatinine'
}

# Regex to capture numeric values + units
value_re = re.compile(
    r'(?P<val>\d{1,4}(?:\.\d+)?)\s*'
    r'(?P<unit>g\/dl|gm\/dl|g%|mg\/dl|mmol\/l|\/ul|/µl|10\^3\/ul|10\^9\/l|lakhs|lakh)?',
    re.I
)

def find_parameter_value(line):
    """
    Try to find (parameter, value, unit) in a given text line.
    """
    for pat, name in synonyms.items():
        if re.search(pat, line, re.I):
            m = value_re.search(line)
            if m:
                val = float(m.group('val'))
                unit = (m.group('unit') or '').strip()

                # Normalize units
                val, unit = convert_unit(val, unit, parameter=name)

                return {
                    "parameter": name,
                    "value": val,
                    "unit": unit,
                    "raw": line.strip()
                }
    return None

def parse_text(text):
    """
    Parse full OCR text into structured results.
    """
    results = []
    for line in text.splitlines():
        res = find_parameter_value(line)
        if res:
            results.append(res)
    return results
