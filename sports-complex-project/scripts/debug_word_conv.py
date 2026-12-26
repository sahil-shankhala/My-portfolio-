import os
import sys
sys.stdout.reconfigure(line_buffering=True)
import win32com.client

print("[1] Script started", flush=True)
docx_file = os.path.abspath("Sports_Complex_Management_Project_Report.docx")
pdf_file = os.path.abspath("Sports_Complex_Management_Project_Report.pdf")

print(f"[2] docx_file: {docx_file}", flush=True)
print(f"[3] pdf_file: {pdf_file}", flush=True)

try:
    print("[4] Launching Word COM...", flush=True)
    word = win32com.client.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    print("[5] Word launched successfully.", flush=True)

    print("[6] Opening document...", flush=True)
    doc = word.Documents.Open(docx_file, ReadOnly=True, ConfirmConversions=False)
    print(f"[7] Document opened: {doc.Name}, Pages: {doc.ComputeStatistics(2)}", flush=True)

    print("[8] Saving as PDF (SaveAs2)...", flush=True)
    # wdFormatPDF = 17
    doc.SaveAs2(pdf_file, FileFormat=17)
    print(f"[9] Saved PDF successfully! Size: {os.path.getsize(pdf_file)}", flush=True)

    doc.Close(False)
    word.Quit()
    print("[10] Finished and Word closed cleanly.", flush=True)

except Exception as e:
    print(f"[!] Exception: {e}", flush=True)
    import traceback
    traceback.print_exc()
