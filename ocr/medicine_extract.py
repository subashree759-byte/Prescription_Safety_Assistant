
import json
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

print("Starting Medicine Extraction...")

# Read OCR output
text_path = BASE_DIR / "outputs" / "result.txt"

if not text_path.exists():
    print("OCR result file not found!")
    raise SystemExit

text = text_path.read_text(encoding="utf-8")

# Load medicine database
db_path = BASE_DIR / "database" / "medicines.json"

with open(db_path, "r", encoding="utf-8") as file:
    medicines = json.load(file)

print("\nMEDICINE EXTRACTION")
print("-------------------")

found = False

for item in medicines:
    name = item["medicine_name"]

    if re.search(r"\b" + re.escape(name) + r"\b", text, re.IGNORECASE):
        print("Medicine found:", name)
        found = True

if not found:
    print("No matching medicine found.")

print("\nExtraction completed!")
