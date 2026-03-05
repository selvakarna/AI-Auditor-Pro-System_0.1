import pdfplumber
import pytesseract
from PIL import Image
import re


def extract_text_from_pdf(file):

    text = ""

    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text

    return text


def extract_text_from_image(file):

    image = Image.open(file)
    text = pytesseract.image_to_string(image)

    return text


def extract_financial_fields(text):

    data = {}

    patterns = {
        "PAN": r"[A-Z]{5}[0-9]{4}[A-Z]{1}",
        "Gross Salary": r"GROSS.*?(\d{3,})",
        "Net Salary": r"NET.*?(\d{3,})",
        "Income Tax": r"INCOME TAX.*?(\d{2,})",
        "Invoice Amount": r"TOTAL.*?(\d{2,})",
        "Interest": r"INTEREST.*?(\d{2,})"
    }

    for key, pattern in patterns.items():

        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            data[key] = match.group(1) if len(match.groups()) else match.group()
        else:
            data[key] = ""

    return data
