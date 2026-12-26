import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn
import os, sys, json, re
from docx2pdf import convert
import fitz

sys.stdout.reconfigure(encoding='utf-8')

with open('extracted_food_pdf/pages_clean.json', 'r', encoding='utf-8') as f:
    pages_clean = json.load(f)

doc = docx.Document()

# Setup Section 1: Front Matter
sec1 = doc.sections[0]
sec1.page_width = Inches(8.27)
sec1.page_height = Inches(11.69)
sec1.top_margin = Inches(0.75)
sec1.bottom_margin = Inches(0.75)
sec1.left_margin = Inches(0.8)
sec1.right_margin = Inches(0.8)
sec1.header.is_linked_to_previous = False
sec1.footer.is_linked_to_previous = False

# Set Normal style
style_normal = doc.styles['Normal']
font = style_normal.font
font.name = 'Times New Roman'
font.size = Pt(12)
font.color.rgb = RGBColor(0, 0, 0)
style_normal.paragraph_format.line_spacing = 1.15
style_normal.paragraph_format.space_after = Pt(4)
style_normal.paragraph_format.space_before = Pt(0)
style_normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

def set_cell_margins(cell, top=80, bottom=80, left=100, right=100):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                      f'<w:top w:w="{top}" w:type="dxa"/>'
                      f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
                      f'<w:left w:w="{left}" w:type="dxa"/>'
                      f'<w:right w:w="{right}" w:type="dxa"/>'
                      f'</w:tcMar>')
    tcPr.append(tcMar)

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_borders(cell, top=None, bottom=None, left=None, right=None):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(r'<w:tcBorders xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"/>')
    borders = {'top': top, 'bottom': bottom, 'left': left, 'right': right}
    for b_name, b_val in borders.items():
        if b_val:
            el = parse_xml(f'<w:{b_name} xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
                           f'w:val="{b_val.get("val", "single")}" '
                           f'w:sz="{b_val.get("sz", 4)}" '
                           f'w:space="0" '
                           f'w:color="{b_val.get("color", "auto")}"/>')
            tcBorders.append(el)
        else:
            el = parse_xml(f'<w:{b_name} xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" w:val="none"/>')
            tcBorders.append(el)
    tcPr.append(tcBorders)

def add_header_border(p):
    pPr = p._p.get_or_add_pPr()
    pBdr = parse_xml(r'<w:pBdr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                     r'<w:bottom w:val="single" w:sz="6" w:space="4" w:color="888888"/>'
                     r'</w:pBdr>')
    pPr.append(pBdr)

def add_footer_border(p):
    pPr = p._p.get_or_add_pPr()
    pBdr = parse_xml(r'<w:pBdr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                     r'<w:top w:val="single" w:sz="6" w:space="4" w:color="888888"/>'
                     r'</w:pBdr>')
    pPr.append(pBdr)

def add_field(p, field_name):
    run = p.add_run()
    fld1 = OxmlElement('w:fldChar')
    fld1.set(qn('w:fldCharType'), 'begin')
    instr = OxmlElement('w:instrText')
    instr.set(qn('xml:space'), 'preserve')
    instr.text = field_name
    fld2 = OxmlElement('w:fldChar')
    fld2.set(qn('w:fldCharType'), 'separate')
    fld3 = OxmlElement('w:fldChar')
    fld3.set(qn('w:fldCharType'), 'end')
    run._r.append(fld1)
    run._r.append(instr)
    run._r.append(fld2)
    run._r.append(fld3)

def add_chapter_title(doc, chapter_num, chapter_name):
    p1 = doc.add_paragraph()
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p1.paragraph_format.space_before = Pt(6)
    p1.paragraph_format.space_after = Pt(2)
    p1.paragraph_format.keep_with_next = True
    r1 = p1.add_run(f"Chapter {chapter_num}")
    r1.font.name = 'Times New Roman'
    r1.font.size = Pt(16)
    r1.font.bold = True

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(10)
    p2.paragraph_format.keep_with_next = True
    r2 = p2.add_run(chapter_name)
    r2.font.name = 'Times New Roman'
    r2.font.size = Pt(16)
    r2.font.bold = True

# ==================== FRONT PAGES ====================

# Page 1: Cover
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(16)
p.paragraph_format.space_after = Pt(14)
r = p.add_run("[Food Donation And Management System]")
r.font.name = 'Times New Roman'
r.font.size = Pt(22)
r.font.bold = True

college_logo = 'docs/diagrams/college_logo.png'
if not os.path.exists(college_logo):
    college_logo = 'extracted_food_pdf/images/page_1_img_1_21.jpeg'
p_img = doc.add_paragraph()
p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_img.paragraph_format.space_after = Pt(8)
p_img.add_run().add_picture(college_logo, width=Inches(1.5))

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(2)
r = p.add_run("Atmiya University")
r.font.name = 'Times New Roman'
r.font.size = Pt(16)
r.font.bold = True

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(2)
r = p.add_run("Faculty of Business & Commerce")
r.font.name = 'Times New Roman'
r.font.size = Pt(13)
r.font.bold = True

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(2)
r = p.add_run("Department of Computer Science")
r.font.name = 'Times New Roman'
r.font.size = Pt(13)
r.font.bold = True

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(14)
r = p.add_run("Yogidham Gurukul, Kalawad Road, Rajkot - 360005")
r.font.name = 'Times New Roman'
r.font.size = Pt(11)
r.font.italic = True

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(12)
r = p.add_run("BCA (Semester - V)")
r.font.name = 'Times New Roman'
r.font.size = Pt(13)
r.font.bold = True

tbl = doc.add_table(rows=1, cols=2)
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
tbl.columns[0].width = Inches(3.3)
tbl.columns[1].width = Inches(3.3)

c0 = tbl.cell(0, 0)
c1 = tbl.cell(0, 1)
set_cell_borders(c0)
set_cell_borders(c1)

p0 = c0.paragraphs[0]
p0.paragraph_format.line_spacing = 1.15
p0.paragraph_format.space_after = Pt(2)
r = p0.add_run("Prepared By:\n")
r.font.bold = True
r.font.name = 'Times New Roman'
r.font.size = Pt(11.5)
r = p0.add_run("Makwana Dhruvi (243180601050)\n")
r.font.name = 'Times New Roman'
r.font.size = Pt(11)
r = p0.add_run("Gajare Sujal (243180601027)")
r.font.name = 'Times New Roman'
r.font.size = Pt(11)

p1 = c1.paragraphs[0]
p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p1.paragraph_format.line_spacing = 1.15
p1.paragraph_format.space_after = Pt(2)
r = p1.add_run("Guided By:\n")
r.font.bold = True
r.font.name = 'Times New Roman'
r.font.size = Pt(11.5)
r = p1.add_run("Prof. Krunal Khakhkhar\n")
r.font.name = 'Times New Roman'
r.font.size = Pt(11)
r = p1.add_run("Prof. Sheetal Tank")
r.font.name = 'Times New Roman'
r.font.size = Pt(11)

doc.add_page_break()

# Helper for Certificate Pages
def add_cert_body(doc, name, enr):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(12)
    r = p.add_run("CERTIFICATE OF COMPLETION")
    r.font.name = 'Times New Roman'
    r.font.size = Pt(17)
    r.font.bold = True

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("Atmiya University")
    r.font.name = 'Times New Roman'
    r.font.size = Pt(14)
    r.font.bold = True

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(16)
    r = p.add_run("Faculty of Business & Commerce\nDepartment of Computer Science")
    r.font.name = 'Times New Roman'
    r.font.size = Pt(12)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.2
    p.paragraph_format.space_after = Pt(10)
    p.add_run("This is to certify that ")
    r = p.add_run(f"Mr./Ms. {name} (Enrollment No: {enr})")
    r.font.bold = True
    p.add_run(" has successfully completed the project work entitled ")
    r = p.add_run('"[Food Donation And Management System]"')
    r.font.bold = True
    p.add_run(" in partial fulfillment of the requirements for the award of the degree of ")
    r = p.add_run("Bachelor of Computer Applications (BCA) - Semester V")
    r.font.bold = True
    p.add_run(" during the academic year ")
    r = p.add_run("2025-2026.")
    r.font.bold = True

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.2
    p.paragraph_format.space_after = Pt(20)
    p.add_run("The project work has been carried out under our supervision and guidance, and to the best of our knowledge, the work presented here is original and has not been submitted elsewhere for the award of any degree or diploma.")

def add_cert_sigs(doc):
    tbl = doc.add_table(rows=2, cols=3)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.columns[0].width = Inches(2.2)
    tbl.columns[1].width = Inches(2.2)
    tbl.columns[2].width = Inches(2.2)

    labels = [
        ("Prof. Krunal Khakhkhar", "Internal Guide"),
        ("Prof. Sheetal Tank", "Internal Guide"),
        ("Dr. Vishal Vachhani", "Head of Department"),
        ("Internal Examiner", "Signature"),
        ("External Examiner", "Signature"),
        ("Date: ____________", "Place: Rajkot")
    ]

    for i in range(2):
        for j in range(3):
            cell = tbl.cell(i, j)
            set_cell_borders(cell)
            idx_l = i * 3 + j
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(16)
            p.paragraph_format.space_after = Pt(2)
            r = p.add_run(f"{labels[idx_l][0]}\n")
            r.font.name = 'Times New Roman'
            r.font.size = Pt(10)
            r.font.bold = True
            r = p.add_run(labels[idx_l][1])
            r.font.name = 'Times New Roman'
            r.font.size = Pt(9.5)

# Page 2: Certificate 1
add_cert_body(doc, "Makwana Dhruvi", "243180601050")
add_cert_sigs(doc)
doc.add_page_break()

# Page 3: Certificate 2
add_cert_body(doc, "Gajare Sujal", "243180601027")
add_cert_sigs(doc)
doc.add_page_break()

# Page 4: Declaration
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(10)
p.paragraph_format.space_after = Pt(16)
r = p.add_run("DECLARATION")
r.font.name = 'Times New Roman'
r.font.size = Pt(17)
r.font.bold = True

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p.paragraph_format.line_spacing = 1.2
p.paragraph_format.space_after = Pt(12)
p.add_run("We hereby declare that the project entitled ")
r = p.add_run('"[Food Donation And Management System]"')
r.font.bold = True
p.add_run(" submitted to ")
r = p.add_run("Atmiya University, Rajkot")
r.font.bold = True
p.add_run(", for the award of the degree of ")
r = p.add_run("Bachelor of Computer Applications (BCA) - Semester V")
r.font.bold = True
p.add_run(" is an original piece of work done by us under the supervision of ")
r = p.add_run("Prof. Krunal Khakhkhar")
r.font.bold = True
p.add_run(" and ")
r = p.add_run("Prof. Sheetal Tank.")
r.font.bold = True

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
p.paragraph_format.line_spacing = 1.2
p.paragraph_format.space_after = Pt(16)
p.add_run("We also declare that this report has not been submitted previously in part or in full for the award of any degree, diploma, or any other academic title.")

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(16)
p.paragraph_format.space_after = Pt(2)
r = p.add_run("Date: ____________\nPlace: Rajkot")
r.font.name = 'Times New Roman'
r.font.size = Pt(11)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p.paragraph_format.space_before = Pt(10)
p.paragraph_format.space_after = Pt(2)
r = p.add_run("Makwana Dhruvi (243180601050)\n")
r.font.name = 'Times New Roman'
r.font.size = Pt(11)
r.font.bold = True
r = p.add_run("Gajare Sujal (243180601027)\n")
r.font.name = 'Times New Roman'
r.font.size = Pt(11)
r.font.bold = True
r = p.add_run("(Signature of Students)")
r.font.name = 'Times New Roman'
r.font.size = Pt(10)
r.font.italic = True

doc.add_page_break()

# Page 5: Acknowledgment
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(10)
p.paragraph_format.space_after = Pt(16)
r = p.add_run("ACKNOWLEDGMENT")
r.font.name = 'Times New Roman'
r.font.size = Pt(17)
r.font.bold = True

ack_text = [
    "We take this opportunity to express our sincere gratitude and deep respect to everyone who helped us in the successful completion of our project, \"Food Donation And Management System\".",
    "First and foremost, we would like to express our sincere thanks to our respected Project Guides Prof. Krunal Khakhkhar and Prof. Sheetal Tank for their invaluable guidance, continuous support, encouragement, and constructive feedback throughout the development of this project. Their insights helped us immensely at every stage of the project work.",
    "We also extend our sincere gratitude to Dr. Vishal Vachhani, Head of the Department of Computer Science, for providing the necessary facilities and a conducive academic environment to carry out our project work smoothly.",
    "We are thankful to Atmiya University for providing excellent infrastructure and laboratory facilities which enabled us to develop, test, and refine our system.",
    "Finally, we express our heartfelt thanks to our parents, family members, and friends for their constant encouragement, moral support, and motivation throughout the course of this study."
]

for para in ack_text:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(8)
    r = p.add_run(para)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(11.5)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p.paragraph_format.space_before = Pt(14)
p.paragraph_format.space_after = Pt(2)
r = p.add_run("Makwana Dhruvi (243180601050)\n")
r.font.name = 'Times New Roman'
r.font.size = Pt(11)
r.font.bold = True
r = p.add_run("Gajare Sujal (243180601027)")
r.font.name = 'Times New Roman'
r.font.size = Pt(11)
r.font.bold = True

doc.add_page_break()

# Page 6: Table of Content Part 1
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(14)
p.paragraph_format.space_after = Pt(14)
r = p.add_run("Table of Content")
r.font.name = 'Times New Roman'
r.font.size = Pt(16)
r.font.bold = True

toc1 = [
    ("CHAPTER 1", "", True),
    ("1. Introduction", "1", True),
    ("   1.1 Project Overview", "1", False),
    ("   1.2 Objectives", "1", False),
    ("   1.3 Purpose", "2", False),
    ("CHAPTER 2", "", True),
    ("2. Survey of Technology", "3", True),
    ("   2.1 Technology Selection", "3", False),
    ("   2.2 Tools & Platforms", "3", False),
    ("CHAPTER 3", "", True),
    ("3. Requirement Analysis", "4", True),
    ("   3.1 System Requirements", "4 to 5", False),
    ("   3.2 Feasibility Study", "6 to 8", False),
    ("   3.3 Flowchart Diagram", "9", False),
    ("   3.4 DFD All Diagrams", "10", False),
    ("       DFD Level 0", "10", False),
    ("       DFD Level 1 - Admin", "11", False),
    ("       DFD Level 1 - Donor", "12", False),
    ("       DFD Level 1 - NGO", "13", False),
    ("       DFD Level 2 - Admin", "14", False),
    ("       DFD Level 2 - Donor", "15", False),
    ("       DFD Level 2 - NGO", "16", False),
    ("   3.5 ER Diagram", "17", False),
    ("   3.6 State Chart Diagram", "18", False),
    ("   3.7 Sequence Diagram", "19", False),
    ("   3.8 Use Case Diagram", "20", False),
    ("   3.9 Event Table", "21", False),
]

tbl_t1 = doc.add_table(rows=len(toc1), cols=2)
tbl_t1.alignment = WD_TABLE_ALIGNMENT.CENTER
tbl_t1.columns[0].width = Inches(5.6)
tbl_t1.columns[1].width = Inches(1.0)

for idx, (title, page_str, is_b) in enumerate(toc1):
    c0 = tbl_t1.cell(idx, 0)
    c1 = tbl_t1.cell(idx, 1)
    c0.width = Inches(5.6)
    c1.width = Inches(1.0)
    set_cell_borders(c0)
    set_cell_borders(c1)
    set_cell_margins(c0, top=20, bottom=20, left=30, right=30)
    set_cell_margins(c1, top=20, bottom=20, left=30, right=30)

    p0 = c0.paragraphs[0]
    p0.paragraph_format.space_before = Pt(1 if not is_b else 3)
    p0.paragraph_format.space_after = Pt(1)
    r0 = p0.add_run(title)
    r0.font.name = 'Times New Roman'
    r0.font.size = Pt(10.5 if not is_b else 11)
    r0.font.bold = is_b

    p1 = c1.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p1.paragraph_format.space_before = Pt(1 if not is_b else 3)
    p1.paragraph_format.space_after = Pt(1)
    r1 = p1.add_run(page_str)
    r1.font.name = 'Times New Roman'
    r1.font.size = Pt(10.5 if not is_b else 11)
    r1.font.bold = is_b

doc.add_page_break()

# Page 7: Table of Content Part 2
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(14)
p.paragraph_format.space_after = Pt(14)
r = p.add_run("Table of Content")
r.font.name = 'Times New Roman'
r.font.size = Pt(16)
r.font.bold = True

toc2 = [
    ("CHAPTER 4", "", True),
    ("4. Data Dictionary", "22", True),
    ("   4.1 Data Dictionary", "22 to 23", False),
    ("CHAPTER 5", "", True),
    ("5. IMPLEMENTATION CODES & SCREENSHOT", "24", True),
    ("   5.1 Introduction", "24", False),
    ("   5.2 Main source code", "24", False),
    ("   5.3 Implementation codes & screenshots", "25 to 69", False),
    ("CHAPTER 6", "", True),
    ("6. Test & Report", "70", True),
    ("   6.1 Testing Approach", "70", False),
    ("   6.2 Test Report", "71", False),
    ("CHAPTER 7", "", True),
    ("7. Conclusion & Reference", "72", True),
    ("   7.1 Conclusion", "72", False),
    ("   7.2 Future scope", "73", False),
    ("   7.3 Reference", "74", False),
]

tbl_t2 = doc.add_table(rows=len(toc2), cols=2)
tbl_t2.alignment = WD_TABLE_ALIGNMENT.CENTER
tbl_t2.columns[0].width = Inches(5.6)
tbl_t2.columns[1].width = Inches(1.0)

for idx, (title, page_str, is_b) in enumerate(toc2):
    c0 = tbl_t2.cell(idx, 0)
    c1 = tbl_t2.cell(idx, 1)
    c0.width = Inches(5.6)
    c1.width = Inches(1.0)
    set_cell_borders(c0)
    set_cell_borders(c1)
    set_cell_margins(c0, top=20, bottom=20, left=30, right=30)
    set_cell_margins(c1, top=20, bottom=20, left=30, right=30)

    p0 = c0.paragraphs[0]
    p0.paragraph_format.space_before = Pt(1 if not is_b else 3)
    p0.paragraph_format.space_after = Pt(1)
    r0 = p0.add_run(title)
    r0.font.name = 'Times New Roman'
    r0.font.size = Pt(10.5 if not is_b else 11)
    r0.font.bold = is_b

    p1 = c1.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p1.paragraph_format.space_before = Pt(1 if not is_b else 3)
    p1.paragraph_format.space_after = Pt(1)
    r1 = p1.add_run(page_str)
    r1.font.name = 'Times New Roman'
    r1.font.size = Pt(10.5 if not is_b else 11)
    r1.font.bold = is_b

# ==================== MAIN BODY SECTION ====================
body_sec = doc.add_section(docx.enum.section.WD_SECTION.NEW_PAGE)
body_sec.header.is_linked_to_previous = False
body_sec.footer.is_linked_to_previous = False

# Restart page numbering at 1
el_pg = OxmlElement('w:pgNumType')
el_pg.set(qn('w:start'), '1')
body_sec._sectPr.append(el_pg)

# Header
hdr = body_sec.header
p_hdr = hdr.paragraphs[0]
p_hdr.text = ""
p_hdr.paragraph_format.tab_stops.add_tab_stop(Inches(6.67), WD_TAB_ALIGNMENT.RIGHT)
r = p_hdr.add_run("BCA SEM-5")
r.font.name = 'Times New Roman'
r.font.size = Pt(11)
r.font.bold = True
p_hdr.add_run("\t")
r = p_hdr.add_run("FOOD DONATION AND MANAGEMENT SYSTEM")
r.font.name = 'Times New Roman'
r.font.size = Pt(11)
r.font.bold = True
add_header_border(p_hdr)

# Footer
ftr = body_sec.footer
p_ftr = ftr.paragraphs[0]
p_ftr.text = ""
p_ftr.paragraph_format.tab_stops.add_tab_stop(Inches(3.33), WD_TAB_ALIGNMENT.CENTER)
p_ftr.paragraph_format.tab_stops.add_tab_stop(Inches(6.67), WD_TAB_ALIGNMENT.RIGHT)

r = p_ftr.add_run("243180601050/243180601027")
r.font.name = 'Times New Roman'
r.font.size = Pt(11)
r.font.bold = True

p_ftr.add_run("\t")
r = p_ftr.add_run("MAKWANA DHRUVI/GAJARE SUJAL")
r.font.name = 'Times New Roman'
r.font.size = Pt(11)
r.font.bold = True

p_ftr.add_run("\t")
r = p_ftr.add_run()
r.font.name = 'Times New Roman'
r.font.size = Pt(11)
r.font.bold = True
add_field(p_ftr, 'PAGE')
add_footer_border(p_ftr)

# ----------------- CHAPTER 1 TO 7 GENERATION -----------------
xref_to_path = {
    749: ('extracted_food_pdf/images/page_16_img_1_749.jpeg', 3.3, 4.5),    # Flowchart (tall)
    790: ('extracted_food_pdf/images/page_17_img_1_790.jpeg', 5.2, None),   # DFD 0
    819: ('extracted_food_pdf/images/page_18_img_1_819.jpeg', 3.7, None),   # DFD 1 Admin
    841: ('extracted_food_pdf/images/page_19_img_1_841.jpeg', 3.7, None),   # DFD 1 Donor
    858: ('extracted_food_pdf/images/page_20_img_1_858.jpeg', 3.7, None),   # DFD 1 NGO
    876: ('extracted_food_pdf/images/page_21_img_1_876.jpeg', 2.8, 3.2),    # DFD 2 Admin
    894: ('extracted_food_pdf/images/page_22_img_1_894.jpeg', 2.3, 2.7),    # DFD 2 Donor
    911: ('extracted_food_pdf/images/page_23_img_1_911.jpeg', 2.5, 3.2),    # DFD 2 NGO
    928: ('extracted_food_pdf/images/page_24_img_1_928.jpeg', 5.2, None),   # ER
    966: ('extracted_food_pdf/images/page_25_img_1_966.jpeg', 5.2, None),   # State Chart
    984: ('extracted_food_pdf/images/page_26_img_1_984.jpeg', 5.2, None),   # Sequence
    1014: ('extracted_food_pdf/images/page_27_img_1_1014.jpeg', 5.2, None), # Use Case
    1042: ('extracted_food_pdf/images/page_28_img_1_1042.jpeg', 5.8, None), # Event Table
    1082: ('extracted_food_pdf/images/page_29_img_1_1082.png', 5.6, None),  # admin table
    1083: ('extracted_food_pdf/images/page_29_img_2_1083.png', 5.6, None),  # donations table
    1112: ('extracted_food_pdf/images/page_30_img_2_1112.png', 5.6, None),  # users table
    1211: ('extracted_food_pdf/images/page_32_img_1_1211.jpeg', 5.4, None), # Fig 1 top
    1212: ('extracted_food_pdf/images/page_32_img_2_1212.png', 5.4, None),  # Fig 1 btm
    1521: ('extracted_food_pdf/images/page_38_img_1_1521.jpeg', 4.8, None), # Fig 2
    1531: ('extracted_food_pdf/images/page_39_img_1_1531.jpeg', 4.5, None), # Fig 3
    1677: ('extracted_food_pdf/images/page_42_img_1_1677.jpeg', 4.5, None), # Fig 4
    1802: ('extracted_food_pdf/images/page_45_img_1_1802.jpeg', 4.5, None), # Fig 5
    1948: ('extracted_food_pdf/images/page_48_img_1_1948.jpeg', 4.8, None), # Fig 6
    1956: ('extracted_food_pdf/images/page_49_img_1_1956.jpeg', 4.5, None), # Fig 7
    2100: ('extracted_food_pdf/images/page_52_img_1_2100.jpeg', 4.5, None), # Fig 8
    2244: ('extracted_food_pdf/images/page_55_img_1_2244.jpeg', 4.5, None), # Fig 9
    2388: ('extracted_food_pdf/images/page_58_img_1_2388.png', 5.4, None),  # Fig 10
    2424: ('extracted_food_pdf/images/page_59_img_1_2424.png', 5.4, None),  # Fig 11
    2425: ('extracted_food_pdf/images/page_59_img_2_2425.png', 5.4, None),  # Fig 12
    2446: ('extracted_food_pdf/images/page_60_img_1_2446.png', 5.4, None),  # Fig 13
    2454: ('extracted_food_pdf/images/page_61_img_1_2454.png', 5.4, None),  # Fig 14
    2490: ('extracted_food_pdf/images/page_62_img_1_2490.png', 4.5, None),  # Fig 15
    2491: ('extracted_food_pdf/images/page_62_img_2_2491.jpeg', 5.4, None), # Fig 16
    2502: ('extracted_food_pdf/images/page_63_img_1_2502.png', 5.4, None),  # Fig 17
    2503: ('extracted_food_pdf/images/page_63_img_2_2503.png', 5.4, None),  # Fig 18
    2522: ('extracted_food_pdf/images/page_64_img_1_2522.jpeg', 5.6, None), # Fig 19
    2985: ('extracted_food_pdf/images/page_73_img_1_2985.png', 5.4, None),  # Fig 20
    3019: ('extracted_food_pdf/images/page_74_img_1_3019.png', 5.4, None),  # Fig 21
    3020: ('extracted_food_pdf/images/page_74_img_2_3020.png', 5.4, None),  # Fig 22
    3037: ('extracted_food_pdf/images/page_75_img_1_3037.png', 5.0, None),  # Fig 23
    3092: ('extracted_food_pdf/images/page_78_img_1_3092.jpeg', 5.8, None), # Fig 24 (Test table)
}

code_pages = {26, 27, 28, 29, 30, 33, 34, 36, 37, 39, 40, 43, 44, 46, 47, 49, 50, 58, 59, 60, 61, 62, 63, 64, 65, 69}

def is_block_starter(ls):
    if not ls: return False
    if ls.startswith("Chapter ") or ls.startswith("Figure ") or ls.startswith("igure 11:"): return True
    if "Code Explanation:" in ls or ls.startswith("http://") or ls.startswith("https://"): return True
    if any(ls.startswith(pref) for pref in ["1.", "2.", "3.", "4.", "5.", "6.", "7.", "8.", "9.", "10.", "DFD ", "5.IMPLEMENTATION"]): return True
    if any(ls.startswith(pref) for pref in ["Hardware Requirements", "Software Requirements", "Operating System Requirements", "Data Stores", "Relationships:", "Technology Used:", "Test Report:", "TEST REPORT", "D1 ", "D2 ", "D3 ", "D4 "]): return True
    if any(ls.startswith(b) for b in ["➢", "✓", "•", "1)", "2)"]): return True
    if ls[0] in ['\u27a2', '\uf0b7', '•', '-']: return True
    return False

# Iterate through numbered pages 1 to 74
for page_info in pages_clean[7:]:
    pnum = page_info['numbered_page']
    lines = page_info['lines']
    imgs = page_info['images']

    in_code_mode = False
    is_code_p = pnum in code_pages

    idx = 0
    while idx < len(lines):
        line = lines[idx]
        ls = line.strip()
        if not ls:
            idx += 1
            continue

        # Chapter titles
        if ls.startswith("Chapter ") and idx + 1 < len(lines):
            c_num = ls.split()[1]
            c_name = lines[idx + 1].strip()
            add_chapter_title(doc, c_num, c_name)
            idx += 2
            continue

        # Headings
        if (ls.startswith("1.") or ls.startswith("2.") or ls.startswith("3.") or ls.startswith("4.") or 
            ls.startswith("5.") or ls.startswith("6.") or ls.startswith("7.") or ls.startswith("DFD ") or
            ls == "5.IMPLEMENTATION"):
            # Check if this is a section heading
            if any(ls.startswith(pref) for pref in ["1.1", "1.2", "1.3", "2.1", "2.2", "2.3", "3.1", "3.2", "3.3", "3.4", "3.5", "3.6", "3.7", "3.8", "3.9", "4.1", "5.1", "5.2", "5.3", "6.1", "6.2", "7.1", "7.2", "7.3", "5.IMPLEMENTATION"]):
                p = doc.add_paragraph()
                p.paragraph_format.space_before = Pt(6)
                p.paragraph_format.space_after = Pt(3)
                p.paragraph_format.keep_with_next = True
                r = p.add_run(ls)
                r.font.name = 'Times New Roman'
                r.font.size = Pt(14)
                r.font.bold = True
                idx += 1
                continue
            elif any(ls.startswith(pref) for pref in ["1. admin:", "2. donations:", "3. ngo:", "4. users:", "1. Dashboard:", "2. Donors:", "3. Donations:", "4. NGOs:", "5. Logout:", "1. Reduce Food Wastage", "2. Connect Donors and NGOs", "3. Simplify the Donation Process", "4. Help Needy People", "5. Maintain Transparency and Accountability", "1. Unit Testing", "2. Integration Testing", "3. System Testing", "4. User Interface Testing", "5. Database Testing", "6. Acceptance Testing", "1. Mobile Application", "2. Location-Based Matching", "3. Real-Time Notifications", "4. Food Donation Tracking", "5. Food Expiry Management", "6. Improved Security", "7. Cloud-Based System", "8. AI-Based Features", "DFD Level 0", "DFD Level 1", "DFD Level 2"]):
                p = doc.add_paragraph()
                p.paragraph_format.space_before = Pt(4)
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.keep_with_next = True
                r = p.add_run(ls)
                r.font.name = 'Times New Roman'
                r.font.size = Pt(13)
                r.font.bold = True
                idx += 1
                continue

        # Figure / Caption
        if ls.startswith("Figure ") or ls.startswith("igure 11:"):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(ls)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(13)
            r.font.bold = True
            idx += 1
            continue

        # Code header
        if "Code Explanation:" in ls:
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(ls)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(13)
            r.font.bold = True
            r.font.underline = True
            in_code_mode = True
            idx += 1
            continue

        # Sub-bullets / headers
        if (ls.startswith("Hardware Requirements") or ls.startswith("Software Requirements") or 
            ls.startswith("Operating System Requirements") or ls.startswith("Data Stores") or ls.startswith("Relationships:") or
            ls.startswith("Technology Used:") or ls.startswith("Test Report:") or ls.startswith("TEST REPORT") or
            any(ls.startswith(pref) for pref in ["D1 ", "D2 ", "D3 ", "D4 "])):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(ls)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(12)
            r.font.bold = True
            idx += 1
            continue

        # Bullets
        if any(ls.startswith(b) for b in ["➢", "✓", "•", "1)", "2)", "\u27a2", "\uf0b7", "-"]):
            b_lines = [ls]
            idx += 1
            while idx < len(lines) and not is_code_p:
                nxt = lines[idx].strip()
                if not nxt:
                    idx += 1
                    continue
                if is_block_starter(nxt):
                    break
                b_lines.append(nxt)
                idx += 1

            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.25)
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.15
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            r = p.add_run(" ".join(b_lines))
            r.font.name = 'Times New Roman'
            r.font.size = Pt(12)
            continue

        # References URLs
        if ls.startswith("http://") or ls.startswith("https://"):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.3)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(3)
            r = p.add_run(ls)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(11)
            r.font.color.rgb = RGBColor(0, 102, 204)
            r.font.underline = True
            idx += 1
            continue

        # Code lines
        if in_code_mode or is_code_p:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.2)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.05
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(line)
            r.font.name = 'Consolas'
            r.font.size = Pt(9.5)
            idx += 1
            continue

        # Normal text paragraph - collect consecutive normal lines
        p_lines = [ls]
        idx += 1
        while idx < len(lines):
            nxt = lines[idx].strip()
            if not nxt:
                idx += 1
                continue
            if is_block_starter(nxt):
                break
            p_lines.append(nxt)
            idx += 1

        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2 if pnum in [14, 15, 16] else 3)
        p.paragraph_format.line_spacing = 1.08 if pnum in [14, 15, 16] else 1.15
        r = p.add_run(" ".join(p_lines))
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)

    # Insert images for this page
    if imgs:
        if pnum == 23:
            # Under 3. ngo: replace duplicated donations table with correct ngo table
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.space_before = Pt(4)
            p_img.paragraph_format.space_after = Pt(4)
            p_img.add_run().add_picture('extracted_food_pdf/images/ngo_table_corrected.png', width=Inches(5.8))

            # Under 4. users:
            p_img2 = doc.add_paragraph()
            p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img2.paragraph_format.space_before = Pt(4)
            p_img2.paragraph_format.space_after = Pt(4)
            p_img2.add_run().add_picture('extracted_food_pdf/images/page_30_img_2_1112.png', width=Inches(5.8))
        elif pnum == 71: # Test Report page
            test_cases = [
                ("TC01", "Admin, Donor and NGO Registration", "Unit Testing", "Valid registration details for Admin / Donor / NGO", "Registration successful for selected role", "Registration successful for selected role", "✓ Passed"),
                ("TC02", "Admin, Donor and NGO Login", "Unit Testing", "Valid login credentials for Admin / Donor / NGO", "Login successful and redirected to respective dashboard", "Login successful and redirected to respective dashboard", "✓ Passed"),
                ("TC03", "Add Food Donation", "Integration Testing", "Food name, quantity, address, date and description", "Donation added successfully", "Donation added successfully", "✓ Passed"),
                ("TC04", "View My Donations", "System Testing", "Select My Donations", "Donor donations displayed correctly", "Donor donations displayed correctly", "✓ Passed"),
                ("TC05", "NGO View Available Donations", "System Testing", "Open Available Donations", "Available donations displayed correctly", "Available donations displayed correctly", "✓ Passed"),
                ("TC06", "Accept Food Donation", "Integration Testing", "NGO clicks Accept Donation button", "Donation accepted and status updated to Accepted", "Donation accepted and status updated to Accepted", "✓ Passed"),
                ("TC07", "Download Certificate", "System Testing", "Donor clicks Download Certificate button", "Certificate generated with donor name and details", "Certificate generated with donor name and details", "✓ Passed"),
                ("TC08", "Admin Manage Donors", "System Testing", "Admin navigates to Manage Donors", "List of donors displayed with complete details", "List of donors displayed with complete details", "✓ Passed"),
                ("TC09", "Admin Manage NGOs", "System Testing", "Admin navigates to Manage NGOs", "List of NGOs displayed with complete details", "List of NGOs displayed with complete details", "✓ Passed"),
                ("TC10", "User Logout", "Unit Testing", "Click Logout button", "Session terminated and redirected to login page", "Session terminated and redirected to login page", "✓ Passed"),
            ]

            tbl_tc = doc.add_table(rows=len(test_cases) + 1, cols=7)
            tbl_tc.alignment = WD_TABLE_ALIGNMENT.CENTER
            col_widths = [Inches(0.65), Inches(1.15), Inches(0.95), Inches(1.2), Inches(1.2), Inches(1.2), Inches(0.7)]
            headers = ["Test Case\nID", "Test Case\nDescription", "Testing\nType", "Input Data", "Expected Result", "Actual Result", "Status"]

            hdr_row = tbl_tc.rows[0]
            for c_idx, h_text in enumerate(headers):
                cell = hdr_row.cells[c_idx]
                cell.width = col_widths[c_idx]
                set_cell_background(cell, "1F4E79")
                set_cell_margins(cell, top=60, bottom=60, left=60, right=60)
                border_spec = {'sz': 4, 'color': '1F4E79', 'val': 'single'}
                set_cell_borders(cell, top=border_spec, bottom=border_spec, left=border_spec, right=border_spec)
                p = cell.paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(2)
                r = p.add_run(h_text)
                r.font.name = 'Times New Roman'
                r.font.size = Pt(9.5)
                r.font.bold = True
                r.font.color.rgb = RGBColor(255, 255, 255)

            for r_idx, row_data in enumerate(test_cases):
                row = tbl_tc.rows[r_idx + 1]
                bg_color = "F9FBF9" if r_idx % 2 == 1 else "FFFFFF"
                for c_idx, val in enumerate(row_data):
                    cell = row.cells[c_idx]
                    cell.width = col_widths[c_idx]
                    set_cell_background(cell, bg_color)
                    set_cell_margins(cell, top=35, bottom=35, left=45, right=45)
                    border_spec = {'sz': 2, 'color': 'CCCCCC', 'val': 'single'}
                    set_cell_borders(cell, top=border_spec, bottom=border_spec, left=border_spec, right=border_spec)
                    p = cell.paragraphs[0]
                    p.paragraph_format.space_before = Pt(1)
                    p.paragraph_format.space_after = Pt(1)
                    p.paragraph_format.line_spacing = 1.05
                    if c_idx == 0 or c_idx == 6:
                        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    else:
                        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                    r = p.add_run(val)
                    r.font.name = 'Times New Roman'
                    r.font.size = Pt(9)
                    if c_idx == 6:
                        r.font.bold = True
                        r.font.color.rgb = RGBColor(46, 125, 50)
        else:
            for x in imgs:
                if x in xref_to_path:
                    path, width_in, height_in = xref_to_path[x]
                    p_img = doc.add_paragraph()
                    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p_img.paragraph_format.space_before = Pt(3)
                    p_img.paragraph_format.space_after = Pt(4)
                    if height_in:
                        p_img.add_run().add_picture(path, width=Inches(width_in), height=Inches(height_in))
                    else:
                        p_img.add_run().add_picture(path, width=Inches(width_in))

    # Add page break between numbered pages (except on the last page 74)
    if pnum < 74:
        doc.add_page_break()

output_docx = "Food_Donation_Management_System_Formatted.docx"
doc.save(output_docx)
print(f"Document saved successfully as {output_docx}!")

output_pdf = "Food_Donation_Management_System_Formatted.pdf"
print(f"Converting {output_docx} to {output_pdf}...")
convert(output_docx, output_pdf)
print(f"Conversion complete! PDF size: {os.path.getsize(output_pdf)} bytes")

doc_pdf = fitz.open(output_pdf)
print(f"Generated PDF total pages: {len(doc_pdf)}")
