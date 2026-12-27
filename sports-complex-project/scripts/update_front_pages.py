# -*- coding: utf-8 -*-
"""
Update 100 (2).docx with exact Sports Complex Management System project details.
Preserves original document formatting, images (College & GTU logos), and table structure.
"""

import docx
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os
import shutil

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACKUP_PATH = os.path.join(BASE_DIR, "100 (2)_original_backup.docx")
TARGET_PATH = os.path.join(BASE_DIR, "100 (2).docx")

def format_run(run, font_name="Times New Roman", size_pt=14, bold=None):
    run.font.name = font_name
    if size_pt:
        run.font.size = Pt(size_pt)
    if bold is not None:
        run.font.bold = bold

def set_para(p, runs_data, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    """
    runs_data: list of tuples (text, bold_bool, size_pt)
    """
    p.text = ""
    p.alignment = align
    for text, bold, size in runs_data:
        r = p.add_run(text)
        format_run(r, "Times New Roman", size, bold)

def main():
    # 1. Restore fresh from original backup
    shutil.copyfile(BACKUP_PATH, TARGET_PATH)
    doc = docx.Document(TARGET_PATH)
    
    # -------------------------------------------------------------
    # 1. COVER PAGE
    # -------------------------------------------------------------
    # P1: Project Title
    set_para(doc.paragraphs[1], [
        ("SPORTS COMPLEX MANAGEMENT SYSTEM", True, 15)
    ], align=WD_ALIGN_PARAGRAPH.CENTER)

    # P4: College Name
    set_para(doc.paragraphs[4], [
        ("LOKMANYA BBA BCA COLLEGE – 318", True, 14)
    ], align=WD_ALIGN_PARAGRAPH.CENTER)

    # P8: Group Members & Guide Header
    set_para(doc.paragraphs[8], [
        ("Group Members: 2", True, 12),
        ("\t\t\t\tGuide", True, 12)
    ], align=WD_ALIGN_PARAGRAPH.LEFT)

    # P9: Name of Students Header & Guide Name
    set_para(doc.paragraphs[9], [
        ("Name of the Students:", True, 12),
        ("\t\t\tUtsav Dave", True, 12)
    ], align=WD_ALIGN_PARAGRAPH.LEFT)

    # P10: Student 1 & Guide Designation
    set_para(doc.paragraphs[10], [
        ("1) Lil Kathan (243180601046)", True, 12),
        ("          Assistant Professor,", True, 12)
    ], align=WD_ALIGN_PARAGRAPH.LEFT)

    # P11: Student 2 & Guide College
    set_para(doc.paragraphs[11], [
        ("2) Jiger Konkati (243180601039)", True, 12),
        ("       Lokmanya BBA BCA College-318", True, 12)
    ], align=WD_ALIGN_PARAGRAPH.LEFT)

    # -------------------------------------------------------------
    # 2. CERTIFICATE 1 (Lil Kathan)
    # -------------------------------------------------------------
    set_para(doc.paragraphs[23], [
        ("This is to certify that ", False, 14),
        ("Lil Kathan, 243180601046,", True, 14),
        (" a student of ", False, 14),
        ("LOKMANYA BBA BCA COLLEGE – 318", True, 14),
        (", has successfully completed the Minor Project entitled ", False, 14),
        ("“Sports Complex Management System”", True, 14),
        (" under the guidance of ", False, 14),
        ("Asst. Professor Utsav Dave", True, 14),
        (" during the academic year 2026–27.", False, 14)
    ])

    set_para(doc.paragraphs[26], [
        ("We hereby certify that the project work was completed under proper academic guidance and supervision and fulfilled the requirements of the Minor Project course for the academic year 2026–27.", False, 14)
    ])

    # -------------------------------------------------------------
    # 3. CERTIFICATE 2 (Jiger Konkati)
    # -------------------------------------------------------------
    set_para(doc.paragraphs[44], [
        ("This is to certify that ", False, 14),
        ("Jiger Konkati, 243180601039,", True, 14),
        (" a student of ", False, 14)
    ])

    set_para(doc.paragraphs[45], [
        ("LOKMANYA BBA BCA COLLEGE – 318", True, 14),
        (", has successfully completed the Minor Project entitled ", False, 14),
        ("“Sports Complex Management System”", True, 14),
        (" under the guidance of ", False, 14),
        ("Asst. Professor Utsav Dave", True, 14),
        (" during the academic year 2026–27.", False, 14)
    ])

    set_para(doc.paragraphs[48], [
        ("We hereby certify that the project work was completed under proper academic guidance and supervision and fulfilled the requirements of the Minor Project course for the academic year 2026–27.", False, 14)
    ])

    # -------------------------------------------------------------
    # 4. DECLARATION
    # -------------------------------------------------------------
    set_para(doc.paragraphs[66], [
        ("I hereby declare that the ", False, 14),
        ("Minor Project entitled “Sports Complex Management System”", True, 14),
        (" submitted to ", False, 14),
        ("LOKMANYA BBA BCA COLLEGE – 318", True, 14),
        (" is an original work carried out by me under the guidance and supervision of ", False, 14),
        ("Asst. ", True, 14)
    ])

    set_para(doc.paragraphs[68], [
        ("This project has been undertaken as part of the academic requirements for BCA Semester 5 – Minor Project (BC05001081) during the academic year 2026–27. The project work includes problem identification, requirement analysis, system design, implementation, testing, and development of a working prototype in accordance with the prescribed course requirements.", False, 14)
    ])

    set_para(doc.paragraphs[74], [
        ("Title of the Project: Sports Complex Management System", True, 14)
    ])

    # Table 0: Student details in declaration
    tbl = doc.tables[0]
    cell_students = tbl.rows[1].cells[1]
    cell_students.text = ""
    p_tbl = cell_students.paragraphs[0]
    r_t1 = p_tbl.add_run("Lil Kathan (243180601046)\nJiger Konkati (243180601039)")
    format_run(r_t1, "Times New Roman", 12, bold=True)

    # -------------------------------------------------------------
    # 5. ACKNOWLEDGMENT
    # -------------------------------------------------------------
    set_para(doc.paragraphs[80], [
        ("I would like to express my sincere gratitude to all those who have contributed directly or indirectly to the successful completion of my ", False, 14),
        ("Minor Project entitled “Sports Complex Management System”.", True, 14)
    ])

    set_para(doc.paragraphs[82], [
        ("I would also like to express my sincere thanks to the Director, Faculty Members, and Staff of LOKMANYA BBA BCA COLLEGE – 318 for providing the necessary facilities, resources, and a supportive academic environment to complete this project successfully.", False, 14)
    ])

    set_para(doc.paragraphs[91], [
        ("Name: Lil Kathan / Jiger Konkati", True, 14)
    ])

    # Save modified document
    doc.save(TARGET_PATH)
    print(f"[SUCCESS] Updated {TARGET_PATH} accurately!")

if __name__ == "__main__":
    main()
