
import fitz
import pytesseract
import re
from pathlib import Path
from PIL import Image, ImageOps, ImageEnhance
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from io import BytesIO

# ---------------- SETTINGS ----------------

BASE = Path(__file__).parent
INPUT_FOLDER = BASE / "input_pdfs"
OUTPUT_FILE = BASE / "Visiting_Cards_Excel.xlsx"

# Change this path if Tesseract is installed elsewhere
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

DPI = 300

# ------------------------------------------


def extract_text(page):

    pix = page.get_pixmap(dpi=DPI, alpha=False)

    image = Image.open(
        BytesIO(pix.tobytes("png"))
    )

    image = ImageOps.grayscale(image)
    image = ImageOps.autocontrast(image)
    image = ImageEnhance.Contrast(image).enhance(1.5)

    text = pytesseract.image_to_string(
        image,
        lang="eng",
        config="--oem 3 --psm 6"
    )

    return text.strip()


def get_emails(text):

    return list(set(re.findall(
        r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}',
        text
    )))


def get_phones(text):

    matches = re.findall(
        r'(?<!\d)(?:\+?\d[\d\s().-]{7,}\d)(?!\d)',
        text
    )

    phones = []

    for number in matches:

        digits = re.sub(r'\D', '', number)

        if 10 <= len(digits) <= 13:
            if digits not in phones:
                phones.append(digits)

    return phones


def get_websites(text):

    return list(set(re.findall(
        r'\b(?:www\.)?[A-Za-z0-9-]+\.(?:com|in|org|net|co\.in)\b',
        text,
        re.IGNORECASE
    )))


def get_lines(text):

    return [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]


def process_pdf(pdf_file, sheet, card_number):

    doc = fitz.open(pdf_file)

    for i in range(0, len(doc), 2):

        front_page = doc[i]

        front_text = extract_text(front_page)

        # Second page is the back side
        if i + 1 < len(doc):

            back_page = doc[i + 1]
            back_text = extract_text(back_page)

        else:

            back_text = ""

            print(
                f"Warning: {pdf_file.name} "
                f"has an unmatched final page."
            )

        combined_text = front_text + "\n" + back_text

        lines = get_lines(combined_text)

        emails = get_emails(combined_text)
        phones = get_phones(combined_text)
        websites = get_websites(combined_text)

        # Suggestions only: verify against original card
        name = lines[0] if lines else ""
        company = lines[1] if len(lines) > 1 else ""

        card_number += 1

        sheet.append([
            card_number,
            pdf_file.name,
            i + 1,
            i + 2 if i + 1 < len(doc) else "",
            name,
            company,
            "",  # Designation: verify manually
            ", ".join(phones),
            ", ".join(emails),
            ", ".join(websites),
            "",  # Address: verify manually
            front_text,
            back_text,
            combined_text
        ])

    doc.close()

    return card_number


def main():

    INPUT_FOLDER.mkdir(exist_ok=True)

    pdf_files = list(INPUT_FOLDER.glob("*.pdf"))

    if not pdf_files:

        print("No PDF files found in input_pdfs folder.")
        return

    wb = Workbook()

    ws = wb.active
    ws.title = "Visiting Cards"

    headers = [
        "Card No.",
        "PDF File",
        "Front Page",
        "Back Page",
        "Suggested Name",
        "Suggested Company",
        "Designation",
        "Mobile Number",
        "Email",
        "Website",
        "Address",
        "Front OCR Text",
        "Back OCR Text",
        "Combined OCR Text"
    ]

    ws.append(headers)

    card_number = 0

    for pdf_file in pdf_files:

        print("Processing:", pdf_file.name)

        try:

            card_number = process_pdf(
                pdf_file,
                ws,
                card_number
            )

        except Exception as error:

            print("Error:", pdf_file.name, error)

    # Excel formatting
    for cell in ws[1]:

        cell.font = Font(
            bold=True,
            color="FFFFFF"
        )

        cell.fill = PatternFill(
            "solid",
            fgColor="1F4E78"
        )

        cell.alignment = Alignment(
            horizontal="center",
            wrap_text=True
        )

    widths = [
        10, 28, 12, 12, 28, 30, 22,
        22, 32, 28, 35, 45, 45, 60
    ]

    for col, width in enumerate(widths, 1):

        ws.column_dimensions[
            get_column_letter(col)
        ].width = width

    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

    for row in ws.iter_rows(min_row=2):

        for cell in row:

            cell.alignment = Alignment(
                vertical="top",
                wrap_text=True
            )

    wb.save(OUTPUT_FILE)

    print("--------------------------------")
    print("PROCESS COMPLETED")
    print("Total cards:", card_number)
    print("Excel file:", OUTPUT_FILE)
    print("--------------------------------")


if __name__ == "__main__":

    main()
