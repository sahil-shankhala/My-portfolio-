import os
import sys
from docx2pdf import convert

docx_path = os.path.abspath("Sports_Complex_Management_Project_Report.docx")
pdf_path = os.path.abspath("Sports_Complex_Management_Project_Report.pdf")

print(f"Converting:\n  IN:  {docx_path}\n  OUT: {pdf_path}")
try:
    convert(docx_path, pdf_path)
    print("SUCCESS: Converted to PDF!")
except Exception as e:
    print(f"ERROR: {e}")
