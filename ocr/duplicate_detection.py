
import json
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Read OCR text
text_file = BASE_DIR / "outputs" / "result.txt"
text = text_file.read_text(encoding="utf-8")

# Load medicine database
database_file = BASE_DIR / "database" / "medicines.json"

with open(database_file, "r", encoding="utf-8") as file:
    medicines = json.load(file)

print("DUPLICATE MEDICINE DETECTION")
print("---------------------------")

for item in medicines:
    name = item["medicine_name"]

    pattern = r"\b" + re.escape(name) + r"\b"

    count = len(re.findall(pattern, text, re.IGNORECASE))

    if count > 1:
        print("Repeated medicine mention:", name)
        print("Number of mentions:", count)

print("Detection completed!")
