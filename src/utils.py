# src/utils.py
import json
import os

def save_json(data, filename="report.json", out_dir="outputs"):
    """
    Save parsed results as JSON file in outputs/ folder.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, filename)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    return path


def convert_unit(value, unit, parameter=None):
    """
    Normalize messy lab units into standard forms.
    Returns (normalized_value, normalized_unit).
    """

    if not unit:
        return value, ""

    unit = unit.lower().strip()

    # Hemoglobin - standardize to g/dL
    if parameter == "Hemoglobin":
        if unit in ["g%", "gm/dl", "g/dl"]:
            return value, "g/dL"

    # WBC - standardize to /µL
    if parameter == "WBC":
        if "10^3" in unit or "x10^3/ul" in unit:
            return value * 1000, "/µL"
        if "10^9" in unit:
            return value * 1000000, "/µL"
        if "/ul" in unit:
            return value, "/µL"

    # Platelets - standardize to /µL
    if parameter == "Platelets":
        if "lakh" in unit or "lakhs" in unit:
            return value * 100000, "/µL"
        if "10^3" in unit:
            return value * 1000, "/µL"
        if "/ul" in unit:
            return value, "/µL"

    # Glucose/Cholesterol - standardize to mg/dL
    if parameter in ["Glucose", "Cholesterol"]:
        if unit == "mmol/l":
            return round(value * 18.0, 2), "mg/dL"
        if unit == "mg/dl":
            return value, "mg/dL"

    return value, unit
