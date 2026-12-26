import os
import sys
import time
import win32com.client

docx_file = os.path.abspath("Sports_Complex_Management_Project_Report.docx")
pdf_file = os.path.abspath("Sports_Complex_Management_Project_Report.pdf")

print(f"Starting Word COM conversion...\nInput:  {docx_file}\nOutput: {pdf_file}")
word = None
doc = None
try:
    word = win32com.client.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    doc = word.Documents.Open(docx_file, ReadOnly=True)
    doc.ExportAsFixedFormat(
        OutputFileName=pdf_file,
        ExportFormat=17,
        OpenAfterExport=False,
        OptimizeFor=0,
        CreateBookmarks=1
    )
    print(f"SUCCESS: Exported PDF successfully! Size: {os.path.getsize(pdf_file)} bytes")
except Exception as e:
    print(f"ERROR: {e}")
finally:
    if doc:
        try:
            doc.Close(False)
        except Exception:
            pass
    if word:
        try:
            word.Quit()
        except Exception:
            pass
