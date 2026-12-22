
import cv2
import pytesseract
import os

# Connect to Tesseract OCR
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

# Read prescription image
image = cv2.imread("samples/sample.png")

if image is None:
    print("Error: Prescription image not found!")
else:
    # Convert image to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Extract text
    text = pytesseract.image_to_string(
        gray,
        lang="eng"
    )

    # Display result
    print("\nPRESCRIPTION OCR RESULT")
    print("-----------------------")
    print(text)

    # Save output
    os.makedirs("outputs", exist_ok=True)

    with open("outputs/result.txt", "w", encoding="utf-8") as file:
        file.write(text)

    print("\nOCR text saved successfully!")
