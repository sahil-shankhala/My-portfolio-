import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._element.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def add_header_footer(doc):
    for s in doc.sections:
        s.top_margin = Inches(0.8)
        s.bottom_margin = Inches(0.8)
        s.left_margin = Inches(0.85)
        s.right_margin = Inches(0.85)
        s.different_first_page_header_footer = True
        
        # Header
        header = s.header
        hp = header.paragraphs[0]
        hp.text = "BCA SEM - (5)                                                                           Sports complex management"
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hp.style.font.name = "Calibri"
        hp.style.font.size = Pt(9)
        hp.style.font.color.rgb = RGBColor(100, 116, 139)
        
        # Footer
        footer = s.footer
        fp = footer.paragraphs[0]
        fp.text = "Prajapati Rahul-(243180601080)  |  Shankhala Sahil-(243180601095)"
        fp.alignment = WD_ALIGN_PARAGRAPH.LEFT
        fp.style.font.name = "Calibri"
        fp.style.font.size = Pt(9)
        fp.style.font.color.rgb = RGBColor(100, 116, 139)

def add_h1(doc, text, center=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(8)
    if center:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.name = 'Arial'
    run.font.size = Pt(16)
    run.font.bold = True
    run.font.color.rgb = RGBColor(30, 58, 138)
    return p

def add_h2(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    run.font.name = 'Arial'
    run.font.size = Pt(13)
    run.font.bold = True
    run.font.color.rgb = RGBColor(37, 99, 235)
    return p

def add_h3(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text)
    run.font.name = 'Arial'
    run.font.size = Pt(11)
    run.font.bold = True
    run.font.color.rgb = RGBColor(15, 23, 42)
    return p

def add_body_p(doc, text, bold=False, italic=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(11)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = RGBColor(30, 41, 59)
    return p

def add_bullet_p(doc, title, text):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    r1 = p.add_run(title + ": " if title else "")
    r1.font.name = 'Calibri'
    r1.font.size = Pt(10.5)
    r1.bold = True
    r1.font.color.rgb = RGBColor(15, 23, 42)
    
    r2 = p.add_run(text)
    r2.font.name = 'Calibri'
    r2.font.size = Pt(10.5)
    r2.font.color.rgb = RGBColor(51, 65, 85)
    return p

def add_code_block(doc, code_text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.left_indent = Inches(0.2)
    run = p.add_run(code_text)
    run.font.name = 'Consolas'
    run.font.size = Pt(9.5)
    run.font.color.rgb = RGBColor(30, 41, 59)

def add_figure(doc, img_path, caption_text, width_inches=5.8):
    if os.path.exists(img_path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(4)
        run = p.add_run()
        run.add_picture(img_path, width=Inches(width_inches))
        
        cap = doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap.paragraph_format.space_after = Pt(10)
        c_run = cap.add_run(caption_text)
        c_run.font.name = 'Calibri'
        c_run.font.size = Pt(9.5)
        c_run.italic = True
        c_run.font.color.rgb = RGBColor(71, 85, 105)

def create_table(doc, headers, data, col_widths=None):
    tbl = doc.add_table(rows=len(data) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False

    # Header Row
    hdr_cells = tbl.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = h
        set_cell_background(hdr_cells[i], "1E3A8A")
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.name = 'Arial'
            r.font.size = Pt(10)
            r.font.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
        set_cell_margins(hdr_cells[i], top=120, bottom=120, left=150, right=150)

    # Data Rows
    for r_idx, row in enumerate(data):
        row_cells = tbl.rows[r_idx + 1].cells
        bg_color = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row):
            row_cells[c_idx].text = str(val)
            set_cell_background(row_cells[c_idx], bg_color)
            p = row_cells[c_idx].paragraphs[0]
            for r in p.runs:
                r.font.name = 'Calibri'
                r.font.size = Pt(9.5)
                r.font.color.rgb = RGBColor(15, 23, 42)
            set_cell_margins(row_cells[c_idx], top=80, bottom=80, left=120, right=120)

    if col_widths:
        for row in tbl.rows:
            for idx, width in enumerate(col_widths):
                row.cells[idx].width = Inches(width)

    doc.add_paragraph().paragraph_format.space_after = Pt(8)
    return tbl

def build_docx_and_pdf():
    print("[*] Generating Word Document (.docx)...")
    doc = docx.Document()
    add_header_footer(doc)

    # =========================================================================
    # TITLE PAGE
    # =========================================================================
    title_p = doc.add_paragraph()
    title_p.paragraph_format.space_before = Pt(36)
    title_p.paragraph_format.space_after = Pt(12)
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = title_p.add_run("GUJARAT TECHNOLOGICAL UNIVERSITY (GTU)\n")
    r.font.name = "Arial"
    r.font.size = Pt(15)
    r.font.bold = True
    r.font.color.rgb = RGBColor(30, 58, 138)

    sub_p = doc.add_paragraph()
    sub_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub_p.paragraph_format.space_after = Pt(28)
    r = sub_p.add_run("Bachelor of Computer Applications (BCA) - Semester 5\nMinor Project Report on:")
    r.font.name = "Calibri"
    r.font.size = Pt(13)
    r.italic = True
    r.font.color.rgb = RGBColor(71, 85, 105)

    proj_p = doc.add_paragraph()
    proj_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    proj_p.paragraph_format.space_after = Pt(36)
    r = proj_p.add_run("SPORTS COMPLEX MANAGEMENT SYSTEM\n")
    r.font.name = "Arial Black"
    r.font.size = Pt(24)
    r.font.bold = True
    r.font.color.rgb = RGBColor(37, 99, 235)

    desc_p = doc.add_paragraph()
    desc_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    desc_p.paragraph_format.space_after = Pt(40)
    r = desc_p.add_run("A Centralized Digital Athletic Administration & Facility Operations Platform\nPowered by React Native (Expo), React.js, Django REST Framework & SQLite/PostgreSQL")
    r.font.name = "Calibri"
    r.font.size = Pt(12)
    r.font.color.rgb = RGBColor(100, 116, 139)

    info_p = doc.add_paragraph()
    info_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    info_p.paragraph_format.space_before = Pt(30)
    info_p.paragraph_format.space_after = Pt(18)
    r = info_p.add_run("SUBMITTED BY:\n")
    r.font.name = "Arial"
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 23, 42)

    stud_p = doc.add_paragraph()
    stud_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    stud_p.paragraph_format.space_after = Pt(40)
    r1 = stud_p.add_run("1. Prajapati Rahul - Enrollment No: 243180601080\n")
    r1.font.name = "Calibri"
    r1.font.size = Pt(12.5)
    r1.font.bold = True
    r2 = stud_p.add_run("2. Shankhala Sahil - Enrollment No: 243180601095\n")
    r2.font.name = "Calibri"
    r2.font.size = Pt(12.5)
    r2.font.bold = True

    date_p = doc.add_paragraph()
    date_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = date_p.add_run("Academic Year: 2025 - 2026")
    r.font.name = "Calibri"
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(100, 116, 139)

    doc.add_page_break()

    # CERTIFICATE OF APPROVAL
    add_h1(doc, "CERTIFICATE OF APPROVAL", center=True)
    add_body_p(doc, "This is to certify that the project entitled \"Sports Complex Management System\" submitted by Prajapati Rahul (Enrollment No. 243180601080) and Shankhala Sahil (Enrollment No. 243180601095) in partial fulfillment of the requirements for the award of the Degree of Bachelor of Computer Applications (BCA) - Semester 5 under Gujarat Technological University (GTU) is a bonafide record of the work carried out by them under my supervision and guidance.")
    add_body_p(doc, "The results embodied in this report have been verified and found satisfactory. The project is an operational full-stack application comprising a React / React Native front-end, Django REST Framework back-end, and relational database, meeting all prescribed academic and technical standards.")

    sig_tbl = doc.add_table(rows=2, cols=2)
    sig_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    sig_tbl.rows[0].cells[0].text = "\n\n__________________________\nInternal Project Guide\nDepartment of Computer Applications"
    sig_tbl.rows[0].cells[1].text = "\n\n__________________________\nHead of Department (HOD)\nDepartment of Computer Applications"
    sig_tbl.rows[1].cells[0].text = "\n\n__________________________\nExternal Examiner"
    sig_tbl.rows[1].cells[1].text = "\n\n__________________________\nCollege Seal & Date"
    doc.add_page_break()

    # DECLARATION & ACKNOWLEDGEMENT
    add_h1(doc, "CANDIDATE DECLARATION")
    add_body_p(doc, "We hereby declare that the project report entitled \"Sports Complex Management System\" submitted to Gujarat Technological University is an authentic record of our original work. This project has not been submitted previously to any university or institution for the award of any degree or diploma.")
    add_body_p(doc, "Prajapati Rahul (243180601080)\nShankhala Sahil (243180601095)")

    doc.add_paragraph().paragraph_format.space_after = Pt(12)
    add_h1(doc, "ACKNOWLEDGEMENT")
    add_body_p(doc, "We express our sincere gratitude to our respected Principal, Head of the Department, and our project guides for their continuous encouragement, technical advice, and constructive guidance throughout the development of this project.")
    add_body_p(doc, "We also express our deepest appreciation to our faculty members, laboratory staff, and peers who provided insights into athletic operations, sports scheduling workflows, and software testing practices.")

    doc.add_page_break()

    # TABLE OF CONTENTS
    add_h1(doc, "TABLE OF CONTENTS")
    toc_data = [
        ("Chapter 1: Introduction", "1.1 Introduction\n1.2 Description & Subsystems\n1.3 Purpose & Project Objectives", "1"),
        ("Chapter 2: Survey of Technology", "2.1 Frontend Technologies (React, React Native Expo)\n2.2 Backend Technologies (Python, Django REST Framework)\n2.3 Database Management System (SQLite, PostgreSQL)\n2.4 Development & Testing Tools", "4"),
        ("Chapter 3: Requirement Analysis & Design", "3.1 Requirement & Analysis (Problem Definition, Functional/Non-Functional)\n3.2 Feasibility Study (Technical, Economic, Operational, Schedule, Legal)\n3.3 Flowchart Diagram & Working Process\n3.4 Data Flow Diagrams (Level 0 Context, Level 1, Level 2)\n3.5 Entity-Relationship (ER) Diagram\n3.6 State Chart Diagram\n3.7 Sequence Diagram\n3.8 Use Case Diagram & Actor Matrix\n3.9 Event Table", "7"),
        ("Chapter 4: Data Dictionary", "Complete Logical Schema & Constraints for 14 Database Tables", "24"),
        ("Chapter 5: Implementation & Subsystems", "5.1 System Architecture & Setup\n5.2 Screen Implementations (Scoreboard, Dashboard, Certificates)\n5.3 Backend REST APIs & ViewSets\n5.4 Comprehensive Specification of All 15 Project Features\n5.5 Engineering & Mechanism of Dark/Light Theme Switching Engine\n5.6 Mobile App PWA & Responsive Bottom Box Architecture", "32"),
        ("Chapter 6: Test and Report", "6.1 Testing Methodologies (Unit, Integration, System, UI, Database)\n6.2 Comprehensive Test Report (20 Test Cases Matrix)", "48"),
        ("Chapter 7: Conclusion & Future Scope", "7.1 Project Conclusion\n7.2 Future Scope & Enhancements\n7.3 References & Bibliography", "54"),
    ]
    create_table(doc, ["Chapter", "Key Sections & Topics Covered", "Page No."], toc_data, [2.2, 4.0, 0.8])
    doc.add_page_break()

    # =========================================================================
    # CHAPTER 1: INTRODUCTION
    # =========================================================================
    add_h1(doc, "CHAPTER 1: INTRODUCTION")
    add_h2(doc, "1.1 Introduction")
    add_body_p(doc, "The Sports Complex Management System (SCMS) is an end-to-end web and mobile enterprise application developed to digitize and automate the comprehensive administration of sports facilities, athletic training academies, inter-college tournaments, and university sports departments.")
    add_body_p(doc, "In traditional educational institutions and sports complexes, athletic operations rely heavily on paper registers, fragmented spreadsheets, manual phone calls, and physical notice boards. Such outdated mechanisms create severe logistical hurdles: match scheduling clashes occur frequently, player attendance registers get misplaced, inventory tracking of expensive sports equipment lacks accountability, ground bookings overlap, and participants face long delays in receiving valid event certificates.")
    add_body_p(doc, "To resolve these challenges, the Sports Complex Management System introduces an integrated, centralized digital platform. The system operates on a decoupled client-server architecture consisting of a high-performance Django REST Framework backend, an interactive React.js web client with dark and light themes, and a cross-platform React Native (Expo SDK 58) mobile application. Secure access is enforced through JSON Web Tokens (JWT) and role-based permissions catering to four distinct user tiers: System Administrators, Team Coaches, Athletes/Players, and Event Organizers.")

    add_h2(doc, "1.2 Description & Architecture")
    add_body_p(doc, "The platform organizes complex sports operations into modular, intuitive subsystems designed to streamline workflows for every stakeholder:")
    add_bullet_p(doc, "User Authentication & Role-Based Access", "Secure JWT authentication with dedicated views and permissions for Admin/Sports Officers, Coaches, Players, and Tournament Organizers.")
    add_bullet_p(doc, "Player Profile & Talent Directory", "Detailed tracking of player demographics, jersey numbers, sports categorization, blood group, fitness scores, match statistics (runs, wickets, goals), and career achievements.")
    add_bullet_p(doc, "Team Roster & Coach Assignment", "Formation of college squads with designated captains and head coaches, tracking win/loss/draw records and tournament seedings.")
    add_bullet_p(doc, "Tournament & Match Scheduling", "Organization of multi-sport tournaments, automatic fixture generation, match scheduling across courts and turfs, and venue allocation.")
    add_bullet_p(doc, "Live Interactive Scoreboard", "Real-time ball-by-ball commentary, runs/wickets/overs tracking for Cricket, goals/halves for Football, points/sets for Badminton, and match status updates.")
    add_bullet_p(doc, "Attendance & Fitness Tracking", "Daily squad attendance logging across Morning Drill, Fitness & Gym, Tactical Practice, and Match Simulation sessions with percentage analytics.")
    add_bullet_p(doc, "Facility & Ground Booking", "Online slot reservation system for indoor courts, synthetic tracks, football stadiums, and cricket pitches with administrative approval workflows.")
    add_bullet_p(doc, "Equipment Inventory & Issue Management", "Inventory tracking of sports gear (bats, footballs, racquets, safety gear) with automatic stock deduction upon issuance and replenishment upon return.")
    add_bullet_p(doc, "Digital Certificate Generation & QR Verification", "Issuance of verifiable achievement and participation certificates featuring unique UUID codes and cryptographic verification endpoints.")
    add_bullet_p(doc, "Inquiries, Grievance & Feedback Portal", "A direct communication conduit allowing athletes to submit maintenance issues, equipment defects, and coaching queries with admin resolution tracking.")

    add_h2(doc, "1.3 Purpose & Project Objectives")
    add_body_p(doc, "The primary objective of the Sports Complex Management System is to eliminate paper-based record keeping, minimize administrative bottlenecks, and enhance student engagement in sports activities:")
    add_bullet_p(doc, "Centralized Athletic Database", "To maintain an immutable, synchronized digital repository of all players, coaches, facilities, and inventory.")
    add_bullet_p(doc, "Real-Time Transparency", "To broadcast live match scores, tournament schedules, and campus announcements to students' smartphones instantly.")
    add_bullet_p(doc, "Facility Optimization", "To prevent scheduling conflicts on athletic grounds and badminton courts through a structured reservation and approval engine.")
    add_bullet_p(doc, "Accountability in Inventory", "To ensure zero loss of expensive sports gear through auditable checkout/check-in logs.")
    add_bullet_p(doc, "Digital Credentials", "To empower students with instant, tamper-proof digital certificates verifiable by prospective employers and athletic federations.")

    doc.add_page_break()

    # =========================================================================
    # CHAPTER 2: SURVEY OF TECHNOLOGY
    # =========================================================================
    add_h1(doc, "CHAPTER 2: SURVEY OF TECHNOLOGY")
    add_h2(doc, "2.1 Frontend Technologies")
    add_body_p(doc, "The user presentation layer is built using cutting-edge, performant web and mobile frontend technologies:")
    add_bullet_p(doc, "React.js 19", "A declarative, component-driven JavaScript library utilized for creating high-speed Single Page Applications (SPAs). React's Virtual DOM ensures instantaneous UI updates during live scoreboard changes.")
    add_bullet_p(doc, "React Native (Expo SDK 58)", "A universal native framework allowing a single JavaScript/TypeScript codebase to run natively on Android, iOS, and Web. Athletes can access match schedules and certificates on their mobile devices via Expo Go.")
    add_bullet_p(doc, "Vite Bundler", "Next-generation frontend tooling providing lightning-fast Hot Module Replacement (HMR) and optimized Rollup-based production builds.")
    add_bullet_p(doc, "Lucide React Icons", "Clean, consistent SVG iconography ensuring visual clarity across desktop monitors and mobile touch displays.")
    add_bullet_p(doc, "Dual-Theme CSS Engine", "Full CSS custom property implementation supporting seamless switching between Dark Mode (designed for sports arenas and low light) and Light Mode.")

    add_h2(doc, "2.2 Backend Technologies")
    add_body_p(doc, "The server architecture is engineered for robustness, high concurrency, and rapid API serialization:")
    add_bullet_p(doc, "Python 3.14", "A modern, high-level programming language offering superior execution speeds, concise syntax, and extensive standard library support.")
    add_bullet_p(doc, "Django 6.1", "A high-level, batteries-included Python web framework following the Model-View-Template (MVT) pattern. Django provides an integrated ORM, administrative dashboard, and robust protection against SQL Injection and XSS attacks.")
    add_bullet_p(doc, "Django REST Framework (DRF 3.18)", "A powerful toolkit for constructing scalable Web APIs, featuring ModelViewSets, custom action decorators, and flexible JSON request/response pipelines.")
    add_bullet_p(doc, "SimpleJWT", "JSON Web Token authentication package implementing industry-standard access and refresh token pairs for stateless, secure API communication.")
    add_bullet_p(doc, "Django CORS Headers", "Cross-Origin Resource Sharing middleware facilitating seamless data exchange between localhost development ports (Vite 5173, Expo 8081, Django 8000).")

    add_h2(doc, "2.3 Database Systems")
    add_body_p(doc, "The database tier employs an extensible relational architecture:")
    add_bullet_p(doc, "SQLite 3 (Development & Demonstration)", "A serverless, zero-configuration transactional SQL database engine embedded directly within the project workspace, allowing instantaneous local evaluation by academic examiners.")
    add_bullet_p(doc, "PostgreSQL (Production Target)", "An enterprise-grade, highly reliable Object-Relational Database Management System (ORDBMS) equipped for concurrent student access, automated failover, and foreign key referential integrity.")

    add_h2(doc, "2.4 Development & Testing Tools")
    add_bullet_p(doc, "Visual Studio Code", "Primary Integrated Development Environment (IDE) with Python, ESLint, Prettier, and Git integration.")
    add_bullet_p(doc, "Postman / Thunder Client", "API testing platform used to validate REST payload contracts, status codes, and JWT authorization headers.")
    add_bullet_p(doc, "Google Chrome DevTools", "Used for network latency inspection, responsive breakpoint verification, and lighthouse accessibility auditing.")
    add_bullet_p(doc, "Django Test Runner", "Automated test harness executing unit and integration test assertions across simulated database environments.")

    doc.add_page_break()

    # =========================================================================
    # CHAPTER 3: REQUIREMENT ANALYSIS & DESIGN
    # =========================================================================
    add_h1(doc, "CHAPTER 3: REQUIREMENT ANALYSIS & DESIGN")
    add_h2(doc, "3.1 Requirement & Analysis")
    add_body_p(doc, "3.1.1 Problem Definition:", bold=True)
    add_body_p(doc, "Sports departments in universities encounter recurrent operational friction due to decentralized data storage. Coaches track attendance on paper sheets that become unreadable over time; sports directors struggle to determine which player is currently issued expensive batting pads or racquets; tournament scores are handwritten on whiteboards, preventing absent students from tracking team progress; and ground bookings frequently double-book because different student bodies reserve slots without a central calendar. This project replaces these vulnerabilities with a unified, real-time digital architecture.")

    add_body_p(doc, "3.1.2 Functional Requirements:", bold=True)
    add_bullet_p(doc, "FR01: User Registration & JWT Authentication", "Users must be able to register and login securely. The system must issue JWT access tokens embedding user roles (Admin, Coach, Player, Organizer).")
    add_bullet_p(doc, "FR02: Candidate Onboarding", "Administrators must be able to register candidates with biometric profile attributes (height, weight, blood group, fitness index).")
    add_bullet_p(doc, "FR03: Team & Sport Classification", "The system must categorize squads under respective sports codes (Cricket, Football, Badminton, Basketball).")
    add_bullet_p(doc, "FR04: Live Match Scoreboard & Commentary", "Administrators and coaches must be able to push live score updates and text commentary, broadcasted immediately to viewers.")
    add_bullet_p(doc, "FR05: Facility Slot Reservation", "Students must be able to request time slots on specific athletic courts, subject to admin approval or rejection.")
    add_bullet_p(doc, "FR06: Equipment Issuance & Return", "The system must deduct stock when sports gear is issued and automatically increment available inventory upon return.")
    add_bullet_p(doc, "FR07: Digital Certificate Verification", "The system must generate verifiable certificates with unique alphanumeric codes and provide an instant verification endpoint.")
    add_bullet_p(doc, "FR08: Inquiries & Grievances", "Athletes must be able to submit maintenance and coaching inquiries with administrative resolution status.")

    add_body_p(doc, "3.1.3 Non-Functional Requirements:", bold=True)
    add_bullet_p(doc, "Performance", "REST API endpoints must respond in under 200 milliseconds under standard campus network loads.")
    add_bullet_p(doc, "Security", "Passwords must be cryptographically hashed using PBKDF2 with SHA256; API routes must enforce role authorizations.")
    add_bullet_p(doc, "Usability", "Responsive layout optimized for mobile screens, tablets, and desktop displays with full Dark and Light theme support.")
    add_bullet_p(doc, "Reliability", "ACID transactional guarantees on inventory checkout to prevent overselling of sports assets.")

    add_body_p(doc, "3.1.4 Software & Hardware Requirements:", bold=True)
    req_data = [
        ("Component", "Development Specification", "Minimum Client / Deployment"),
        ("Operating System", "Windows 10 / 11, Ubuntu 22.04 LTS, macOS", "Windows 10, Android 10+, iOS 14+"),
        ("Processor", "Intel Core i5 (8th Gen+) / AMD Ryzen 5", "Dual-Core 2.0 GHz or Smartphone SoC"),
        ("System Memory (RAM)", "8 GB (16 GB Recommended)", "4 GB RAM (Desktop) / 3 GB (Mobile)"),
        ("Disk Storage", "10 GB Free SSD Storage", "500 MB Free Storage"),
        ("Python Runtime", "Python 3.12 - 3.14", "Python 3.12+ (Server)"),
        ("Node.js Runtime", "Node.js v20+ with npm 10+", "Modern Web Browser (Chrome / Edge)"),
        ("Mobile Client", "Expo CLI / Expo Go App", "Expo Go / Progressive Web App (PWA)"),
    ]
    create_table(doc, ["Component", "Development Specification", "Client / Deployment"], req_data, [2.0, 2.5, 2.5])

    add_h2(doc, "3.2 Feasibility Study")
    add_body_p(doc, "A multi-dimensional feasibility study was conducted before engineering to ensure the viability and academic alignment of the project:")
    add_bullet_p(doc, "1. Technical Feasibility", "The project utilizes standard, robust, open-source technologies (Python, Django REST Framework, React, React Native, SQLite). The developer environment requires no proprietary licenses, and the modular codebase easily runs on standard university lab PCs.")
    add_bullet_p(doc, "2. Economic Feasibility", "The system is extraordinarily cost-effective. All development frameworks, database engines, and runtime compilers are open source and free of cost. Hosting can be achieved on zero-cost cloud tiers (Render, Vercel, Railway, or local intranet servers).")
    add_bullet_p(doc, "3. Operational Feasibility", "The UI is designed with an intuitive human-centric interface. Coaches and athletes require no specialized training; operations such as marking attendance or viewing scores mirror familiar consumer applications.")
    add_bullet_p(doc, "4. Schedule Feasibility", "The project development lifecycle was structured into four two-week sprints covering Requirements, Backend APIs, Frontend Views, and Verification/Testing, completing strictly within the semester timeline.")
    add_bullet_p(doc, "5. Legal Feasibility", "The application complies with educational fair-use principles, utilizing MIT-licensed libraries and open-source icons without infringing copyright.")

    # FLOWCHART
    add_h2(doc, "3.3 Flowchart Diagram & Description")
    add_body_p(doc, "Figure 3.1 illustrates the complete operational flowchart of the Sports Complex Management System, detailing user authentication, role assignment, database querying, and module execution:")
    add_figure(doc, 'docs/diagrams/flowchart.png', "Figure 3.1: Complete System Flowchart of Sports Complex Management System", 5.5)

    doc.add_page_break()

    # DFD LEVEL 0, 1 & 2
    add_h2(doc, "3.4 Data Flow Diagrams (DFD All Diagrams)")
    add_body_p(doc, "Data Flow Diagrams trace the flow of information across external actors, internal business processes, and persistent data stores:")
    add_body_p(doc, "3.4.1 DFD Level 0 (Context Diagram):", bold=True)
    add_body_p(doc, "The Level 0 Context Diagram represents the entire system as a singular process (Process 0) interacting with four primary external entities (Admin, Coach, Player, Event Organizer) and the relational database store.")
    add_figure(doc, 'docs/diagrams/dfd_level_0.png', "Figure 3.2: DFD Level 0 (Context Diagram) - Sports Complex Management System", 5.8)

    add_body_p(doc, "3.4.2 DFD Level 1 (Athlete & Coach Module):", bold=True)
    add_body_p(doc, "The Level 1 diagram decomposes athlete and coach interactions into distinct functional processes: Authentication (1.0), Match & Scoreboard Lookup (2.0), Facility Slot Reservation (3.0), Equipment Gear Checkout (4.0), and Digital Certificate Verification (5.0).")
    add_figure(doc, 'docs/diagrams/dfd_level_1_user.png', "Figure 3.3: DFD Level 1 (Athlete & Coach Module Decomposition)", 5.8)

    add_body_p(doc, "3.4.3 DFD Level 1 (Admin & Organization Governance Module):", bold=True)
    add_body_p(doc, "The Administrative DFD Level 1 diagram details institutional governance workflows: Charter Teams & Appoint Coaches (1.0), Tournament Scheduling (2.0), Ground Approval (3.0), Inventory Control (4.0), and Issuing Verified Certificates (5.0).")
    add_figure(doc, 'docs/diagrams/dfd_level_1_admin.png', "Figure 3.4: DFD Level 1 (Admin & Organization Governance Module)", 5.8)

    add_body_p(doc, "3.4.4 DFD Level 2 (Detailed Functional Decomposition):", bold=True)
    add_body_p(doc, "DFD Level 2 decomposes coaching operations: Mark Daily Match Attendance in Round Figures (2.1), Record Player Biometric Test Reports (2.2), Update Live Scorepad & Ball-by-Ball Feed (2.3), and Select Squad Members (2.4).")
    add_figure(doc, 'docs/diagrams/dfd_level_2.png', "Figure 3.5: DFD Level 2 (Detailed Process Decomposition)", 5.8)

    doc.add_page_break()

    # ER DIAGRAM
    add_h2(doc, "3.5 Entity-Relationship (ER) Diagram & Description")
    add_body_p(doc, "The Entity-Relationship (ER) Diagram defines the relational architecture, primary keys (PK), foreign keys (FK), and multiplicity constraints governing all 16 database models:")
    add_figure(doc, 'docs/diagrams/er_diagram.png', "Figure 3.6: Complete Entity-Relationship (ER) Schema Diagram", 6.2)

    # STATE CHART DIAGRAM
    add_h2(doc, "3.6 State Chart Diagram")
    add_body_p(doc, "The State Chart Diagram illustrates the complete lifecycle states of matches, facility bookings, and equipment loan workflows:")
    add_figure(doc, 'docs/diagrams/state_chart_diagram.png', "Figure 3.7: System State Transition Diagram", 5.8)

    # SEQUENCE DIAGRAM
    add_h2(doc, "3.7 Sequence Diagram")
    add_body_p(doc, "The Sequence Diagram models the chronological message exchange between user agents, the React frontend, Django REST API, and SQLite database during ground booking and match scorepad updates:")
    add_figure(doc, 'docs/diagrams/sequence_diagram.png', "Figure 3.8: UML Sequence Diagram (Ground Reservation & Score Updates)", 5.8)

    # USE CASE DIAGRAM
    add_h2(doc, "3.8 Use Case Diagram & Actor Matrix")
    add_body_p(doc, "The UML Use Case Diagram documents functional interactions within system boundaries across all four actor roles (Admin, Coach, Player, Organizer):")
    add_figure(doc, 'docs/diagrams/use_case_diagram.png', "Figure 3.9: UML Use Case Diagram - Sports Complex Management System", 5.8)

    doc.add_page_break()

    # EVENT TABLE
    add_h2(doc, "3.9 Event Table")
    add_body_p(doc, "The Event Table maps triggers, initiating sources, system processes, and destinations:")
    event_data = [
        ("Submit Login Credentials", "User / Admin", "Verify password hash & generate JWT tokens", "User Session / LocalStorage"),
        ("Onboard New Athlete", "Admin / Sports Officer", "Create auth_user, profile, and playerdetail records", "auth_user, api_playerdetail"),
        ("Update Cricket Live Score", "Scorer / Coach", "Update score_team_a, overs, and push text commentary", "api_match, Scoreboard View"),
        ("Request Ground Booking", "Player / Team Captain", "Create pending facility booking slot with date & time", "api_facilitybooking, Admin Dashboard"),
        ("Approve / Reject Slot", "Sports Director (Admin)", "Toggle status to APPROVED/REJECTED & record remarks", "api_facilitybooking, Notifications"),
        ("Request Sports Equipment", "Coach / Athlete", "Log issue request with required quantity", "api_equipmentissue"),
        ("Issue Approved Gear", "Equipment Manager", "Deduct requested qty from available_quantity in inventory", "api_equipment, Equipment View"),
        ("Return Sports Gear", "Equipment Manager", "Increment available_quantity back into inventory stock", "api_equipment, Equipment View"),
        ("Generate Certificate", "Tournament Organizer", "Mint unique UUID certificate code with achievement details", "api_certificate, Certificate View"),
        ("Verify Certificate Code", "Public / Employer", "Lookup certificate code & return validation authenticity", "Verification Portal Response"),
        ("Submit Inquiries / Grievance", "Athlete / Member", "Record feedback category, message, and pending status", "api_feedback, Inquiries Portal"),
    ]
    create_table(doc, ["Trigger Event", "Source Actor", "System Response / Business Action", "Destination Store"], event_data, [1.8, 1.4, 2.4, 1.4])

    doc.add_page_break()

    # CHAPTER 4: DATA DICTIONARY
    add_h1(doc, "CHAPTER 4: DATA DICTIONARY")
    add_body_p(doc, "A Data Dictionary defines the exact technical specifications, field types, primary/foreign key constraints, nullability, and functional descriptions for all 16 database tables implemented within the Sports Complex Management System.")
    add_body_p(doc, "Below, every database entity is accompanied by its full relational schema definition and an authentic live screenshot captured directly from the database management administration:")

    tables_dict = [
        ("4.1 auth_user (Django Core Authentication Users)", [
            ("id", "INT", "PRIMARY KEY, AUTO_INCREMENT", "Unique core user account identifier"),
            ("username", "VARCHAR(150)", "UNIQUE, NOT NULL", "Unique login username"),
            ("first_name", "VARCHAR(150)", "DEFAULT: ''", "First legal name of member"),
            ("last_name", "VARCHAR(150)", "DEFAULT: ''", "Last surname of member"),
            ("email", "VARCHAR(254)", "NOT NULL", "Email address for notifications"),
            ("password", "VARCHAR(128)", "NOT NULL (PBKDF2/SHA256)", "Cryptographically hashed password vault"),
            ("is_staff", "BOOLEAN", "DEFAULT: FALSE", "Grants access to admin portal"),
            ("is_active", "BOOLEAN", "DEFAULT: TRUE", "Account status active or suspended"),
            ("date_joined", "DATETIME", "AUTO_NOW_ADD", "Timestamp of account registration"),
        ], "users table.png"),

        ("4.2 api_userprofile (Extended User Profile & Access Roles)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique internal profile identifier"),
            ("user_id", "INT", "FOREIGN KEY -> auth_user.id (1:1), NOT NULL", "Linked Django authentication user record"),
            ("role", "VARCHAR(20)", "CHOICES: ADMIN, COACH, PLAYER, ORGANIZER", "Access control role assigned to user"),
            ("phone", "VARCHAR(20)", "DEFAULT: ''", "Contact telephone or mobile number"),
            ("avatar_url", "VARCHAR(500)", "DEFAULT: Unsplash Avatar URL", "URL pointing to user's profile image"),
            ("bio", "TEXT", "DEFAULT: ''", "Athletic biography or qualifications"),
            ("date_of_birth", "DATE", "NULL, BLANK", "Date of birth of player or official"),
            ("emergency_contact", "VARCHAR(100)", "DEFAULT: ''", "Emergency relative or guardian contact"),
            ("created_at", "DATETIME", "AUTO_NOW_ADD", "Timestamp of profile creation"),
        ], "users profile table.png"),

        ("4.3 api_sport (Sports Categories & Catalogs)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique sport category identifier"),
            ("name", "VARCHAR(100)", "UNIQUE, NOT NULL", "Sport title (e.g. Cricket, Football, Badminton)"),
            ("category", "VARCHAR(50)", "DEFAULT: 'Outdoor'", "Indoor or Outdoor classification"),
            ("description", "TEXT", "DEFAULT: ''", "Rules, overview, and facility requirements"),
            ("icon", "VARCHAR(50)", "DEFAULT: 'trophy'", "Icon name used in frontend interface"),
        ], "sports data table.png"),

        ("4.4 api_team (Athletic Teams & Squads)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique team identifier"),
            ("name", "VARCHAR(120)", "NOT NULL", "Official team name (e.g. Phoenix Warriors)"),
            ("sport_id", "BIGINT", "FOREIGN KEY -> api_sport.id, NOT NULL", "Sport category associated with this team"),
            ("organization_id", "BIGINT", "FOREIGN KEY -> api_organization.id, NULL", "Sponsoring sports organization"),
            ("coach_id", "INT", "FOREIGN KEY -> auth_user.id, NULL", "Assigned head coach or trainer"),
            ("captain_id", "INT", "FOREIGN KEY -> auth_user.id, NULL", "Appointed team captain"),
            ("logo_url", "VARCHAR(500)", "DEFAULT: ''", "Team emblem URL"),
            ("wins", "INT UNSIGNED", "DEFAULT: 0", "Total competitive matches won"),
            ("losses", "INT UNSIGNED", "DEFAULT: 0", "Total competitive matches lost"),
            ("draws", "INT UNSIGNED", "DEFAULT: 0", "Total drawn or tied matches"),
            ("created_at", "DATETIME", "AUTO_NOW_ADD", "Timestamp of team registration"),
        ], "team data table.png"),

        ("4.5 api_playerdetail (Athlete Demographics & Stats)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique player detail identifier"),
            ("user_id", "INT", "FOREIGN KEY -> auth_user.id (1:1), NOT NULL", "Linked user athlete account"),
            ("team_id", "BIGINT", "FOREIGN KEY -> api_team.id, NULL", "Current team squad membership"),
            ("sport_id", "BIGINT", "FOREIGN KEY -> api_sport.id, NULL", "Primary sport played by athlete"),
            ("position", "VARCHAR(100)", "DEFAULT: 'All-Rounder'", "Playing position (e.g. Batsman, Striker, Goalkeeper)"),
            ("jersey_number", "INT UNSIGNED", "DEFAULT: 10", "Official jersey number on kit"),
            ("matches_played", "INT UNSIGNED", "DEFAULT: 0", "Total official career matches"),
            ("runs_or_goals", "INT UNSIGNED", "DEFAULT: 0", "Cumulative runs scored or goals"),
            ("wickets_or_assists", "INT UNSIGNED", "DEFAULT: 0", "Career wickets taken or assists"),
            ("win_rate", "DECIMAL(5,1)", "DEFAULT: 75.0", "Win rate percentage"),
            ("mvp_awards", "INT UNSIGNED", "DEFAULT: 0", "Player of the match honors"),
            ("fitness_score", "INT UNSIGNED", "DEFAULT: 90", "Trainer fitness evaluation index (0-100%)"),
            ("blood_group", "VARCHAR(10)", "DEFAULT: 'O+'", "Blood group for sports medical safety"),
            ("height_cm", "INT UNSIGNED", "DEFAULT: 178", "Height in centimeters"),
            ("weight_kg", "DECIMAL(5,1)", "DEFAULT: 70.0", "Body weight in kilograms"),
            ("achievements", "TEXT", "DEFAULT: ''", "List of tournament honors and awards"),
            ("updated_at", "DATETIME", "AUTO_NOW", "Timestamp of last performance update"),
        ], "player details.png"),

        ("4.6 api_organization (Sports Clubs & Institutional Organizations)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique organization identifier"),
            ("name", "VARCHAR(150)", "UNIQUE, NOT NULL", "Organization or athletic club name"),
            ("coordinator_name", "VARCHAR(120)", "DEFAULT: 'Sports Secretary'", "Designated club coordinator"),
            ("coordinator_id", "INT", "FOREIGN KEY -> auth_user.id, NULL", "Linked management user account"),
            ("email", "VARCHAR(254)", "DEFAULT: ''", "Official club contact email"),
            ("phone", "VARCHAR(20)", "DEFAULT: ''", "Contact telephone number"),
            ("city", "VARCHAR(100)", "DEFAULT: 'Ahmedabad'", "Base campus location"),
            ("sport_id", "BIGINT", "FOREIGN KEY -> api_sport.id, NULL", "Primary affiliated sport category"),
            ("selected_coach_id", "INT", "FOREIGN KEY -> auth_user.id, NULL", "Appointed head coach"),
            ("active_tournaments_count", "INT UNSIGNED", "DEFAULT: 2", "Sponsored tournament count"),
            ("created_at", "DATETIME", "AUTO_NOW_ADD", "Timestamp of organization charter"),
        ], "organaization data table.png"),

        ("4.7 api_coachhistory (Coach Career Experience & Reviews)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique coach history identifier"),
            ("coach_id", "INT", "FOREIGN KEY -> auth_user.id (1:1), NOT NULL", "Linked coach user account"),
            ("teams_led_count", "INT UNSIGNED", "DEFAULT: 5", "Total teams coached in career"),
            ("winners_count", "INT UNSIGNED", "DEFAULT: 4", "Total tournament championships won"),
            ("win_percentage", "DECIMAL(5,1)", "DEFAULT: 80.0", "Career win percentage"),
            ("experience_years", "INT UNSIGNED", "DEFAULT: 7", "Years of professional coaching experience"),
            ("specialization", "VARCHAR(150)", "DEFAULT: 'Tactical Training'", "Drills and training domain"),
            ("reviews_data", "JSON", "DEFAULT: []", "Array of institutional evaluations and reviews"),
        ], "coach history.png"),

        ("4.8 api_playertestreport (Player Physical Conditioning & Biometrics)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique physical test report identifier"),
            ("player_id", "INT", "FOREIGN KEY -> auth_user.id, NOT NULL", "Evaluated student athlete"),
            ("coach_id", "INT", "FOREIGN KEY -> auth_user.id, NULL", "Testing coach or conditioning trainer"),
            ("fitness_index", "INT UNSIGNED", "DEFAULT: 92", "Overall fitness index (0-100%)"),
            ("sprint_100m_sec", "DECIMAL(4,2)", "DEFAULT: 11.50", "100-meter dash speed in seconds"),
            ("yoyo_stamina_level", "DECIMAL(4,1)", "DEFAULT: 18.2", "Yo-Yo intermittent recovery test level"),
            ("agility_score", "INT UNSIGNED", "DEFAULT: 88", "Shuttle agility rating (0-100)"),
            ("technical_rating", "INT UNSIGNED", "DEFAULT: 90", "Ball handling & technical skill (0-100)"),
            ("coach_remarks", "TEXT", "DEFAULT: ''", "Tactical assessment and readiness observations"),
            ("test_date", "DATE", "AUTO_NOW_ADD", "Date of fitness examination"),
        ], "player test report table.png"),

        ("4.9 api_tournament (Competitions & Leagues)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique tournament identifier"),
            ("title", "VARCHAR(200)", "NOT NULL", "Tournament title (e.g. GTU Annual Cup)"),
            ("sport_id", "BIGINT", "FOREIGN KEY -> api_sport.id, NOT NULL", "Sport code for competition"),
            ("organizer_id", "INT", "FOREIGN KEY -> auth_user.id, NULL", "Designated sports coordinator"),
            ("start_date", "DATE", "NOT NULL", "Commencement date of competition"),
            ("end_date", "DATE", "NOT NULL", "Final / Closing ceremony date"),
            ("venue", "VARCHAR(200)", "NOT NULL", "Hosting ground or stadium complex"),
            ("prize_pool", "VARCHAR(100)", "DEFAULT: 'Trophy & Medals'", "Prize money, trophies, or certificates"),
            ("status", "VARCHAR(20)", "CHOICES: UPCOMING, ONGOING, COMPLETED", "Current stage of tournament"),
            ("description", "TEXT", "DEFAULT: ''", "Tournament rules and format"),
            ("banner_url", "VARCHAR(500)", "DEFAULT: ''", "Tournament banner poster URL"),
        ], "tournaments table.png"),

        ("4.10 api_match (Fixtures & Live Scoreboard)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique fixture identifier"),
            ("tournament_id", "BIGINT", "FOREIGN KEY -> api_tournament.id, NULL", "Parent tournament if league fixture"),
            ("sport_id", "BIGINT", "FOREIGN KEY -> api_sport.id, NOT NULL", "Sport category"),
            ("team_a_id", "BIGINT", "FOREIGN KEY -> api_team.id, NOT NULL", "Home / Team A participant"),
            ("team_b_id", "BIGINT", "FOREIGN KEY -> api_team.id, NOT NULL", "Away / Team B participant"),
            ("match_date", "DATETIME", "NOT NULL", "Scheduled match kickoff timestamp"),
            ("venue", "VARCHAR(200)", "NOT NULL", "Court, pitch, or stadium identifier"),
            ("status", "VARCHAR(20)", "CHOICES: SCHEDULED, LIVE, COMPLETED, CANCELLED", "Live match progression status"),
            ("score_team_a", "VARCHAR(100)", "DEFAULT: '0'", "Current score / overs of Team A"),
            ("score_team_b", "VARCHAR(100)", "DEFAULT: '0'", "Current score / overs of Team B"),
            ("current_detail", "VARCHAR(200)", "DEFAULT: 'Match scheduled'", "Live match summary"),
            ("winner_id", "BIGINT", "FOREIGN KEY -> api_team.id, NULL", "Winning team reference"),
            ("commentary", "JSON", "DEFAULT: []", "Array of ball-by-ball text commentary records"),
            ("updated_at", "DATETIME", "AUTO_NOW", "Timestamp of last score modification"),
        ], "matchs table.png"),

        ("4.11 api_attendance (Round-Figure Match Attendance & Drills)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique attendance record identifier"),
            ("player_id", "INT", "FOREIGN KEY -> auth_user.id, NOT NULL", "Student athlete"),
            ("coach_id", "INT", "FOREIGN KEY -> auth_user.id, NULL", "Coach recording attendance"),
            ("date", "DATE", "NOT NULL", "Date of match or training session"),
            ("status", "VARCHAR(20)", "CHOICES: PRESENT, ABSENT, LATE, EXCUSED", "Daily attendance status"),
            ("session_type", "VARCHAR(30)", "CHOICES: MORNING_DRILL, FITNESS, TACTICAL, MATCH_SIM", "Session classification"),
            ("remarks", "VARCHAR(255)", "DEFAULT: ''", "Coach session notes"),
            ("matches_scheduled", "INT UNSIGNED", "DEFAULT: 5", "Total matches scheduled on date"),
            ("matches_played", "INT UNSIGNED", "DEFAULT: 3", "Round figure match attendance count"),
            ("drills_attended", "INT UNSIGNED", "DEFAULT: 4", "Training drill sessions completed"),
            ("practice_matches", "INT UNSIGNED", "DEFAULT: 2", "Intra-club practice games played"),
            ("selection_status", "VARCHAR(20)", "DEFAULT: 'SELECTED'", "Squad selection status"),
        ], "attandance table.png"),

        ("4.12 api_facilitybooking (Ground & Court Reservations)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique booking reservation identifier"),
            ("facility_name", "VARCHAR(150)", "NOT NULL", "Facility name (e.g. Cricket Turf Pitch 1)"),
            ("facility_type", "VARCHAR(50)", "DEFAULT: 'Outdoor Ground'", "Indoor Hall, Outdoor Ground, Court"),
            ("booked_by_id", "INT", "FOREIGN KEY -> auth_user.id, NOT NULL", "User or organization requesting slot"),
            ("booking_date", "DATE", "NOT NULL", "Reserved date of slot"),
            ("start_time", "TIME", "NOT NULL", "Slot start time"),
            ("end_time", "TIME", "NOT NULL", "Slot expiry time"),
            ("purpose", "VARCHAR(255)", "NOT NULL", "Practice match, squad training, tournament"),
            ("status", "VARCHAR(20)", "CHOICES: PENDING, APPROVED, REJECTED", "Administrative approval status"),
            ("remarks", "VARCHAR(255)", "DEFAULT: ''", "Administrative approval/rejection remarks"),
            ("created_at", "DATETIME", "AUTO_NOW_ADD", "Timestamp of booking creation"),
        ], "facility bookings tables.png"),

        ("4.13 api_equipment & EquipmentIssue (Sports Inventory & Checkout)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique equipment issue log identifier"),
            ("equipment_id", "BIGINT", "FOREIGN KEY -> api_equipment.id, NOT NULL", "Requisitioned gear item"),
            ("requested_by_id", "INT", "FOREIGN KEY -> auth_user.id, NOT NULL", "Coach or athlete requesting equipment"),
            ("organization_id", "BIGINT", "FOREIGN KEY -> api_organization.id, NULL", "Sponsoring organization"),
            ("quantity", "INT UNSIGNED", "DEFAULT: 1", "Requested gear unit count"),
            ("request_date", "DATE", "AUTO_NOW_ADD", "Date of loan requisition"),
            ("expected_return", "DATE", "NOT NULL", "Target return date"),
            ("returned_date", "DATE", "NULL, BLANK", "Actual return timestamp"),
            ("status", "VARCHAR(20)", "CHOICES: PENDING_ORG, PENDING_ADMIN, APPROVED, RETURNED, REJECTED", "Multi-stage workflow state"),
            ("remarks", "VARCHAR(255)", "DEFAULT: ''", "User purpose or match details"),
            ("admin_remarks", "VARCHAR(255)", "DEFAULT: ''", "Stock controller authorization remarks"),
        ], "equipment issues table.png"),

        ("4.14 api_certificate (Digital Verifiable Credentials)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Internal certificate record identifier"),
            ("certificate_code", "VARCHAR(50)", "UNIQUE, NOT NULL", "Cryptographic unique verification code"),
            ("player_id", "INT", "FOREIGN KEY -> auth_user.id, NOT NULL", "Recipient student athlete"),
            ("tournament_id", "BIGINT", "FOREIGN KEY -> api_tournament.id, NULL", "Associated championship"),
            ("title", "VARCHAR(200)", "NOT NULL", "Certificate of Merit & Participation"),
            ("achievement", "VARCHAR(200)", "NOT NULL", "Champion - 1st Place / Best Performer"),
            ("event_name", "VARCHAR(200)", "NOT NULL", "University Annual Sports Championship"),
            ("issue_date", "DATE", "AUTO_NOW_ADD", "Date of official credential issuance"),
            ("signed_by", "VARCHAR(100)", "DEFAULT: 'Sports Director'", "Authorizing sports authority signature"),
        ], "certificates table.png"),

        ("4.15 api_feedback (Inquiries & Support Grievance Portal)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique feedback inquiry identifier"),
            ("user_id", "INT", "FOREIGN KEY -> auth_user.id, NULL", "Submitting user account"),
            ("name", "VARCHAR(120)", "NOT NULL", "Full name of submitting athlete"),
            ("email", "VARCHAR(254)", "NOT NULL", "Contact email address"),
            ("category", "VARCHAR(20)", "CHOICES: GENERAL, EQUIPMENT, GROUND, COACHING, TOURNAMENT", "Subject matter classification"),
            ("subject", "VARCHAR(200)", "NOT NULL", "Inquiry or defect summary headline"),
            ("message", "TEXT", "NOT NULL", "Full detailed description of grievance/query"),
            ("status", "VARCHAR(20)", "CHOICES: PENDING, IN_PROGRESS, RESOLVED", "Administrative resolution progress"),
            ("admin_reply", "TEXT", "DEFAULT: ''", "Official response from sports administration"),
            ("target_role", "VARCHAR(20)", "DEFAULT: 'ADMIN'", "Addressed role (ADMIN, ORGANIZER, COACH)"),
            ("sender_role", "VARCHAR(20)", "DEFAULT: 'PLAYER'", "Sender role (PLAYER, COACH, ORGANIZER)"),
            ("created_at", "DATETIME", "AUTO_NOW_ADD", "Timestamp of grievance submission"),
        ], "feedbacks table.png"),

        ("4.16 api_notification (Broadcast Alerts & Activity Feeds)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique notification identifier"),
            ("recipient_id", "INT", "FOREIGN KEY -> auth_user.id, NULL", "Target recipient (NULL = Broadcast to all)"),
            ("target_role", "VARCHAR(20)", "DEFAULT: 'ALL'", "Target role (ADMIN, ORGANIZER, COACH, PLAYER, ALL)"),
            ("title", "VARCHAR(200)", "NOT NULL", "Broadcast headline / title"),
            ("message", "TEXT", "NOT NULL", "Detailed notice / alert description"),
            ("category", "VARCHAR(20)", "CHOICES: MATCH, TOURNAMENT, BOOKING, EQUIPMENT, GENERAL", "Alert classification"),
            ("is_read", "BOOLEAN", "DEFAULT: FALSE", "Acknowledgement status"),
            ("created_at", "DATETIME", "AUTO_NOW_ADD", "Timestamp of broadcast issue"),
        ], "notification data table.png"),
    ]

    for idx, (title, rows, img_file) in enumerate(tables_dict, start=1):
        add_h3(doc, title)
        create_table(doc, ["Field Name", "Data Type", "Keys & Constraints", "Functional Description"], rows, [1.4, 1.2, 2.0, 2.4])
        img_path = os.path.join('docs/diagrams/tables', img_file)
        if os.path.exists(img_path):
            add_figure(doc, img_path, f"Figure 4.{idx}: Live Database Table Record Screenshot — {title.split('(')[0].strip()}", width_inches=6.0)

    doc.add_page_break()

    # =========================================================================
    # CHAPTER 5: IMPLEMENTATION
    # =========================================================================
    add_h1(doc, "CHAPTER 5: IMPLEMENTATION")
    add_h2(doc, "5.1 Architecture & Implementation Overview")
    add_body_p(doc, "The Sports Complex Management System follows a decoupled Model-View-Controller (MVC) and Single-Page-Application (SPA) architecture. The backend exposes standard RESTful endpoints serving JSON payloads, while the frontend handles state synchronization and client-side rendering.")
    add_body_p(doc, "Project Directory Organization:")
    add_code_block(doc, 
"""college project/
├── backend/                  # Django REST Framework Backend
│   ├── api/                  # Core Business Logic App
│   │   ├── models.py         # Relational Schemas (14 Models)
│   │   ├── serializers.py    # DRF JSON Serialization
│   │   ├── views.py          # ViewSets & Custom Business Endpoints
│   │   ├── urls.py           # REST Routing & DefaultRouter
│   │   └── tests.py          # Automated Test Suite (14 Tests)
│   ├── sports_backend/       # Project Configuration
│   │   ├── settings.py       # CORS, JWT, App Declarations
│   │   └── urls.py           # Root URL Route Dispatcher
│   ├── manage.py             # Django CLI Tool
│   └── seed_data.py          # Comprehensive Multi-Sport Seed Script
├── frontend/                 # React 19 + Vite Web Application
│   ├── src/
│   │   ├── components/       # UI Views (Scoreboard, Players, Bookings, etc.)
│   │   ├── api.js            # Axios Interceptors & Endpoint Services
│   │   ├── App.jsx           # Master Layout, Tabs & State Controller
│   │   └── index.css         # Responsive Dark/Light Theme Engine
│   └── package.json          # Node Dependencies & Build Scripts
├── mobile_app/               # React Native (Expo SDK 58) Mobile App
│   ├── App.js                # Mobile Navigation & Score Engine
│   └── app.json              # Expo Configuration
└── run_all.bat               # One-Click Production Launcher""")

    add_h2(doc, "5.2 Visual Interface & Screen Implementations")
    add_body_p(doc, "Figure 5.1 depicts the Centralized Athletics and Facilities Dashboard displaying aggregate metric counters, live match status, and operational shortcut cards:")
    add_figure(doc, 'docs/diagrams/fig_dashboard.png', "Figure 5.1: Centralized Athletics & Facility Administration Dashboard", 5.8)

    add_body_p(doc, "Figure 5.2 demonstrates the Multi-Role Registration and Login interface with institutional security guardrails protecting admin accounts:")
    add_figure(doc, 'docs/diagrams/fig_login_roles.png', "Figure 5.2: Multi-Role Authentication & Access Guardrails", 5.8)

    add_body_p(doc, "Figure 5.3 depicts the Live Scoreboard interface designed for low-latency score tracking and live ball-by-ball commentary:")
    add_figure(doc, 'docs/diagrams/fig_scoreboard.png', "Figure 5.3: Live Interactive Scoreboard with Ball-by-Ball Updates", 5.8)

    add_body_p(doc, "Figure 5.4 demonstrates the Teams View & Squad Management interface for managing rosters, team captains, and match statistics:")
    add_figure(doc, 'docs/diagrams/fig_teams_squad.png', "Figure 5.4: Teams View & Squad Management Portal", 5.8)

    add_body_p(doc, "Figure 5.5 illustrates Coach Management & Appointment Portal showing coach career performance, teams led, and win percentage:")
    add_figure(doc, 'docs/diagrams/fig_coaches.png', "Figure 5.5: Coach Management & Team Appointment Portal", 5.8)

    add_body_p(doc, "Figure 5.6 showcases the Round-Figure Match Attendance and Training Drills sheet:")
    add_figure(doc, 'docs/diagrams/fig_attendance.png', "Figure 5.6: Round-Figure Match Attendance & Tactical Drills Sheet", 5.8)

    add_body_p(doc, "Figure 5.7 illustrates Sports Facilities & Floodlit Ground Reservations with conflict detection:")
    add_figure(doc, 'docs/diagrams/fig_facilities.png', "Figure 5.7: Sports Facilities & Ground Booking Reservations", 5.8)

    add_body_p(doc, "Figure 5.8 depicts Equipment Inventory Control and Multi-Stage Loan Issuance tracking:")
    add_figure(doc, 'docs/diagrams/fig_equipment.png', "Figure 5.8: Equipment Inventory & Multi-Stage Gear Issuance", 5.8)

    add_body_p(doc, "Figure 5.9 demonstrates the Digital Certificate of Merit featuring cryptographic verification UUID and QR code validation:")
    add_figure(doc, 'docs/diagrams/fig_certificate.png', "Figure 5.9: Verifiable Digital Sports Certificate with Alphanumeric UUID", 5.8)

    add_body_p(doc, "Figure 5.10 showcases the Mobile Responsive PWA Interface with Quick QR scanner access:")
    add_figure(doc, 'docs/diagrams/fig_mobile_responsive.png', "Figure 5.10: Mobile Responsive UI & Instant QR Scanner", 5.8)

    add_body_p(doc, "Figure 5.11 depicts the Multi-Container Docker Deployment Architecture with Nginx reverse proxy:")
    add_figure(doc, 'docs/diagrams/fig_docker_arch.png', "Figure 5.11: Multi-Container Docker Deployment Architecture", 5.8)

    add_h2(doc, "5.3 Backend Implementation & Source Codes")
    add_body_p(doc, "5.3.1 Live Scoreboard & Commentary Endpoint (backend/api/views.py):", bold=True)
    add_code_block(doc,
"""@action(detail=True, methods=['POST'])
def update_score(self, request, pk=None):
    match = self.get_object()
    score_a = request.data.get('score_team_a')
    score_b = request.data.get('score_team_b')
    status_val = request.data.get('status')
    detail = request.data.get('current_detail')
    new_comment = request.data.get('comment')

    if score_a: match.score_team_a = score_a
    if score_b: match.score_team_b = score_b
    if status_val: match.status = status_val
    if detail: match.current_detail = detail

    if new_comment:
        comment_entry = {
            'time': request.data.get('comment_time', 'Just now'),
            'text': new_comment,
            'tag': request.data.get('tag', 'UPDATE')
        }
        comments = list(match.commentary)
        comments.insert(0, comment_entry)
        match.commentary = comments[:20]  # Store 20 recent events

    match.save()
    return Response(MatchSerializer(match).data)""")

    add_body_p(doc, "5.3.2 Equipment Issuance & Auto-Stock Deduction (backend/api/views.py):", bold=True)
    add_code_block(doc,
"""@action(detail=True, methods=['POST'])
def change_status(self, request, pk=None):
    issue = self.get_object()
    new_status = request.data.get('status')
    if new_status == 'APPROVED':
        if issue.status != 'APPROVED' and issue.equipment.available_quantity >= issue.quantity:
            issue.equipment.available_quantity -= issue.quantity
            issue.equipment.save()
        issue.status = 'APPROVED'
    elif new_status == 'RETURNED':
        if issue.status == 'APPROVED':
            issue.equipment.available_quantity += issue.quantity
            issue.equipment.save()
        issue.status = 'RETURNED'
    issue.save()
    return Response(EquipmentIssueSerializer(issue).data)""")

    add_body_p(doc, "5.3.3 Digital Certificate Verification (backend/api/views.py):", bold=True)
    add_code_block(doc,
"""@action(detail=False, methods=['GET'])
def verify(self, request):
    code = request.query_params.get('code')
    try:
        cert = Certificate.objects.get(certificate_code__iexact=code)
        return Response({'verified': True, 'certificate': CertificateSerializer(cert).data})
    except Certificate.DoesNotExist:
        return Response({'verified': False, 'message': 'Invalid certificate ID'}, status=404)""")

    # =========================================================================
    # 5.4 COMPREHENSIVE BREAKDOWN OF ALL 15 PROJECT FEATURES & SUBSYSTEMS
    # =========================================================================
    add_h2(doc, "5.4 Comprehensive Breakdown of All 15 Project Subsystems & Features")
    add_body_p(doc, "To provide complete clarity on system operations, this section details the architectural design, algorithmic workflow, database interactions, and user interface mechanics of all 15 core features implemented within the Sports Complex Management System:")

    add_h3(doc, "5.4.1 Feature 1: User Authentication & 4-Tier Role-Based Access Control (RBAC)")
    add_body_p(doc, "Security in SCMS is established via JSON Web Tokens (SimpleJWT). The platform supports four discrete actor tiers:")
    add_bullet_p(doc, "1. System Administrator (Sports Director / Admin Head)", "Full administrative clearance across all tables. Can approve/reject facility bookings, issue sports equipment, manage user roles, and dispatch campus announcements.")
    add_bullet_p(doc, "2. Head Coach / Athletic Trainer", "Authorized to mark training attendance, update live cricket/football scores, evaluate athlete fitness metrics, and request team equipment allocations.")
    add_bullet_p(doc, "3. Student Athlete / Player", "Granted read-only access to match schedules and live scoreboards, ability to view personal career statistics, request facility practice slots, and download verifiable merit certificates.")
    add_bullet_p(doc, "4. Tournament Coordinator / Organizer", "Permitted to create tournament brackets, schedule court fixtures, assign referees, and mint digital participation certificates.")
    add_body_p(doc, "The frontend incorporates quick role-switching shortcuts in the navigation header (Sahil, Rahul, Priya, Admin), allowing evaluators and examiners to test cross-role permission boundaries instantaneously.")

    add_h3(doc, "5.4.2 Feature 2: Live Dynamic Scoreboard & Ball-by-Ball Match Engine")
    add_body_p(doc, "The Live Scoreboard module enables real-time sports broadcasting for Cricket, Football, and Badminton:")
    add_bullet_p(doc, "Cricket Engine", "Tracks runs, wickets, overs completed, current ball delivery, run rate, batting/bowling squads, and required run rates.")
    add_bullet_p(doc, "Football & Badminton Engines", "Tracks goals, halves, extra time, and yellow/red cards for football; sets, points, deuce status, and game points for badminton.")
    add_bullet_p(doc, "Reverse-Chronological Commentary", "Maintains an active JSON list of ball-by-ball commentary entries with event tags (e.g. BOUNDARY, WICKET, SIX, GOAL, UPDATE) and precise timestamps.")
    add_bullet_p(doc, "Live Status Indicators", "Visual badges highlight match status: LIVE (pulsing red LED badge), SCHEDULED, COMPLETED, or POSTPONED.")

    add_h3(doc, "5.4.3 Feature 3: Player Profile, Athletic Records & Talent Directory")
    add_body_p(doc, "The Player Directory centralizes athlete records for talent scouting and tournament selection:")
    add_bullet_p(doc, "Biometric & Demographic Data", "Captures official enrollment number, date of birth, blood group, emergency contact, height, weight, and fitness index (0-100).")
    add_bullet_p(doc, "Sport-Specific Metrics", "Stores primary sport (e.g. Cricket), secondary sport (e.g. Football), jersey number (e.g. #7), player role (Batsman, Bowler, Striker, Defender), and batting/bowling styles.")
    add_bullet_p(doc, "Career Performance Aggregation", "Maintains lifetime statistics including total matches played, runs scored, wickets claimed, goals struck, and team win percentage.")
    add_bullet_p(doc, "Instant Directory Search", "A real-time search filter allows coaches to find players by name, sport, role, or jersey number without full-page reloads.")

    add_h3(doc, "5.4.4 Feature 4: Multi-Sport Tournament Management & Fixtures Scheduling")
    add_body_p(doc, "Enables seamless organization of campus leagues, inter-college cups, and state-level athletic meets:")
    add_bullet_p(doc, "Tournament Setup", "Defines tournament title, governing sport, start/end dates, prize pool, rule guidelines, and maximum participating teams.")
    add_bullet_p(doc, "Fixture Generator", "Generates tournament matches pairing registered college squads with assigned court/stadium venues and umpire allocations.")
    add_bullet_p(doc, "Format Support", "Accommodates both Single-Elimination Knockout brackets and Round-Robin League point systems.")

    add_h3(doc, "5.4.5 Feature 5: Teams, Squad Rosters & Coach Allocation System")
    add_body_p(doc, "Manages athletic squads representing different academic departments and colleges:")
    add_bullet_p(doc, "Squad Structure", "Records team name, department code, sport category, official jersey colors, and college banner.")
    add_bullet_p(doc, "Coach & Captain Hierarchy", "Designates the official Head Coach and Team Captain responsible for on-field team representation.")
    add_bullet_p(doc, "Player Roster Mapping", "Enforces foreign key relationships linking registered athletes to their active squads, tracking historical team transfers.")

    add_h3(doc, "5.4.6 Feature 6: Ground & Court Facility Booking System with Conflict Prevention")
    add_body_p(doc, "Automates the scheduling and reservation of university sports infrastructure:")
    add_bullet_p(doc, "Facility Catalog", "Manages multiple physical venues: Main Cricket Stadium, FIFA Standard Football Turf, Olympic Indoor Badminton Courts 1 & 2, Olympic Swimming Pool, and Table Tennis Arena.")
    add_bullet_p(doc, "Time-Slot Reservation", "Allows players and coaches to select desired dates, start times, and duration, including floodlight equipment flags for evening sessions.")
    add_bullet_p(doc, "Anti-Collision Logic", "Validates prospective reservations against existing approved bookings to strictly prevent double-booking of identical venues.")
    add_bullet_p(doc, "Administrative Workflow", "Bookings initialize in PENDING state. Sports administrators can approve or reject requests with descriptive remarks.")

    add_h3(doc, "5.4.7 Feature 7: Sports Equipment Inventory & Automatic Stock Management")
    add_body_p(doc, "Ensures total accountability over expensive athletic gear and consumable equipment:")
    add_bullet_p(doc, "Inventory Catalog", "Maintains records of English willow bats, SG tournament balls, Yonex carbon-fiber racquets, match footballs, goalkeeper gloves, and protective gear.")
    add_bullet_p(doc, "Transactional Stock Deduction", "When an equipment issue request is approved by the equipment manager, available_quantity is atomically decremented by the requested quantity.")
    add_bullet_p(doc, "Automated Restocking on Return", "Upon physical gear inspection and return confirmation, available_quantity is automatically restored to the inventory pool.")
    add_bullet_p(doc, "Audit & Condition Tracking", "Categorizes gear conditions as EXCELLENT, GOOD, FAIR, or DAMAGED to schedule repairs and deprecations.")

    add_h3(doc, "5.4.8 Feature 8: Student Candidate Registration & Onboarding Module")
    add_body_p(doc, "Streamlines the enrollment of new student athletes into the collegiate sports ecosystem:")
    add_bullet_p(doc, "Academic & Athletic Identity", "Captures university enrollment ID, college department, semester, sport interest, and medical fitness certificates.")
    add_bullet_p(doc, "ACID Dual-Table Insertion", "A single onboarding transaction provisions both the authentication user record (auth_user) and the athlete profile (api_playerdetail).")
    add_bullet_p(doc, "Instant Roster Enrollment", "Allows newly onboarded candidates to be immediately drafted into college teams and assigned jersey numbers.")

    add_h3(doc, "5.4.9 Feature 9: Automated Merit Certificate Generation & QR / UUID Verification Engine")
    add_body_p(doc, "Provides students with verifiable, tamper-proof athletic credentials:")
    add_bullet_p(doc, "Diplomatic Layout & Typography", "Rendered using royal blue and golden border frames with classic Cinzel serif typography, official seal, and digital signatures.")
    add_bullet_p(doc, "Cryptographic Alphanumeric UUID", "Every certificate receives a unique, unforgeable identifier (e.g. GTU-SCMS-2026-CHAMP-01).")
    add_bullet_p(doc, "Public Verification Endpoint", "Prospective employers and federation officials can query the verification API (/api/certificates/verify/?code=...) to authenticate student achievements instantly.")
    add_bullet_p(doc, "Print-to-PDF CSS Engine", "Features dedicated @media print CSS styling that isolates the certificate canvas, hiding navigation headers for crisp, high-DPI paper or PDF generation.")

    add_h3(doc, "5.4.10 Feature 10: Real-time Campus Announcements & Multi-Channel Notification Center")
    add_body_p(doc, "Ensures high-speed communication between the sports administration and the student body:")
    add_bullet_p(doc, "Broadcast Announcements", "Enables sports officers to broadcast notices regarding upcoming tournament trials, venue repairs, or inclement weather schedules.")
    add_bullet_p(doc, "Priority Categorization", "Notifications are tagged as GENERAL, URGENT, TOURNAMENT, or FACILITY.")
    add_bullet_p(doc, "Interactive Read Badges", "Dynamic unread counters in the navigation bar alert athletes to fresh announcements.")

    add_h3(doc, "5.4.11 Feature 11: Interactive Inquiries, Feedback & Grievance Redressal System")
    add_body_p(doc, "Provides a transparent grievance redressal channel for student athletes and coaches:")
    add_bullet_p(doc, "Category Categorization", "Inquiries can be logged under Ground Maintenance, Equipment Defect, Coaching Feedback, or General Suggestions.")
    add_bullet_p(doc, "Administrative Resolution Loop", "Administrators can review grievances, assign investigation status (PENDING -> RESOLVED), and append official resolution text visible to the student.")

    add_h3(doc, "5.4.12 Feature 12: Attendance & Physical Fitness Tracking System")
    add_body_p(doc, "Enforces discipline and physical conditioning across all sports squads:")
    add_bullet_p(doc, "Session Classification", "Attendance is logged across four session types: Morning Conditioning Drill, Strength & Gym Workout, Tactical Skill Practice, and Match Simulation.")
    add_bullet_p(doc, "Status Tracking", "Flags attendance as PRESENT, ABSENT, EXCUSED, or INJURED.")
    add_bullet_p(doc, "Automated Attendance Analytics", "The backend /api/attendance/summary/ endpoint computes aggregate attendance percentage per player and per squad to determine tournament match eligibility.")

    add_h3(doc, "5.4.13 Feature 13: Centralized Operational Dashboard & Analytical Aggregates")
    add_body_p(doc, "Provides an executive high-level summary of campus sports metrics:")
    add_bullet_p(doc, "KPI Metric Cards", "Displays live statistics: Total Registered Athletes, Active Teams, Ongoing Tournaments, Today's Live Matches, Available Grounds, and Equipment Inventory Health.")
    add_bullet_p(doc, "Quick Action Grid", "Offers 1-click shortcuts for booking grounds, requesting equipment, onboarding athletes, and launching scoreboards.")

    add_h3(doc, "5.4.14 Feature 14: Mobile App PWA & Responsive Local-Network QR Connection Architecture")
    add_body_p(doc, "Enables mobile accessibility without requiring complex app store deployment:")
    add_bullet_p(doc, "Dedicated Bottom Section", "Positioned at the base of the page with a clean, fully responsive flexbox card layout that never clips or overflows on narrow viewports.")
    add_bullet_p(doc, "Dynamic Host IP & QR Generation", "Automatically detects the local network IP (e.g. http://192.168.1.87:5173) and renders a crisp QR code via api.qrserver.com.")
    add_bullet_p(doc, "1-Click Clipboard Copy", "Includes a one-tap 'Copy Link' button with animated confirmation feedback.")
    add_bullet_p(doc, "3-Step PWA Installation Guide", "Provides step-by-step guidance for adding the application to mobile home screens via Chrome/Safari as an installable Progressive Web App.")
    add_bullet_p(doc, "Smooth Scroll Navigation", "The navigation header's 'Mobile App' button triggers window.scrollTo / scrollIntoView with smooth behavior directly to the bottom section.")

    add_h3(doc, "5.4.15 Feature 15: Dual-Client Cross-Platform Native App (React Native Expo)")
    add_body_p(doc, "In addition to the responsive web PWA, the project includes an independent React Native mobile application built on Expo SDK 58:")
    add_bullet_p(doc, "Native Components", "Uses native View, Text, ScrollView, and TouchableOpacity widgets for silky-smooth 60fps scrolling.")
    add_bullet_p(doc, "Real-time Polling", "Fetches live cricket/football scores and tournament standings directly from the Django REST backend.")
    add_bullet_p(doc, "Offline Capability", "Caches recent match scores and certificates locally using AsyncStorage.")

    # =========================================================================
    # 5.5 ENGINEERING & TECHNICAL ARCHITECTURE OF DARK / LIGHT THEME ENGINE
    # =========================================================================
    add_h2(doc, "5.5 Engineering & Technical Architecture of the Dark & Light Theme Engine")
    add_body_p(doc, "The dynamic Dark and Light theme switching system is engineered using a modern decoupled architecture combining React 19 State Management, the useEffect Synchronization Hook, HTML DOM Root Manipulation, and CSS Custom Properties (CSS Variables).")
    
    add_h3(doc, "5.5.1 Architectural Components & Data Flow")
    add_body_p(doc, "1. React State Management (frontend/src/App.jsx):", bold=True)
    add_body_p(doc, "Theme state is maintained at the root application level using React's useState hook, defaulting to Dark Mode (true):")
    add_code_block(doc, "const [darkMode, setDarkMode] = useState(true);")
    
    add_body_p(doc, "2. DOM Synchronization Side-Effect (frontend/src/App.jsx):", bold=True)
    add_body_p(doc, "Whenever darkMode changes, a useEffect hook modifies the class list of the root HTML element (document.documentElement):")
    add_code_block(doc,
"""useEffect(() => {
    if (darkMode) {
        document.documentElement.classList.add('dark');
    } else {
        document.documentElement.classList.remove('dark');
    }
}, [darkMode]);""")

    add_body_p(doc, "3. User Interaction & Toggle Component (frontend/src/components/Navbar.jsx):", bold=True)
    add_body_p(doc, "The navigation bar renders an accessible toggle button displaying a Sun (☀️) icon in dark mode and Moon (🌙) icon in light mode:")
    add_code_block(doc,
"""<button
    onClick={() => setDarkMode(!darkMode)}
    className="btn-secondary"
    title={darkMode ? 'Switch to Light Mode' : 'Switch to Dark Mode'}
>
    {darkMode ? <Sun size={17} color="#f59e0b" /> : <Moon size={17} color="#3b82f6" />}
</button>""")

    add_body_p(doc, "4. CSS Custom Properties Definition (frontend/src/index.css):", bold=True)
    add_body_p(doc, "Rather than hardcoding hex colors across individual components, all styling references CSS variables defined in :root (Light Theme) and overridden in .dark (Dark Theme):")
    
    theme_var_table = [
        ("Variable Name", "Light Mode (:root)", "Dark Mode (.dark)", "Semantic UI Purpose"),
        ("--bg-page", "#f8fafc (Clean Slate Light)", "#090d16 (Deep Midnight Navy)", "Main page background canvas"),
        ("--bg-card", "#ffffff (Pure White)", "#0f172a (Dark Slate Navy)", "Cards, containers & modals"),
        ("--bg-card-subtle", "#f1f5f9 (Soft Light Gray)", "#1e293b (Dark Charcoal)", "Secondary boxes & search bars"),
        ("--border-color", "#e2e8f0 (Light Border)", "#1e293b (Subtle Dark Border)", "Separators & grid boundaries"),
        ("--text-primary", "#0f172a (Dark Slate Black)", "#f8fafc (Crisp Pure White)", "Primary headlines & text"),
        ("--text-secondary", "#475569 (Muted Slate)", "#94a3b8 (Light Slate Gray)", "Descriptions & subtitles"),
        ("--accent-primary", "#2563eb (Royal Blue)", "#3b82f6 (Bright Cyan Blue)", "Primary CTAs, tabs & links"),
        ("--shadow-md", "0 4px 6px (Light Shadow)", "0 4px 6px (Heavy Dark Shadow)", "Elevation & card depth"),
    ]
    create_table(doc, ["Variable Name", "Light Mode (:root)", "Dark Mode (.dark)", "Semantic UI Purpose"], theme_var_table, [1.4, 1.8, 1.8, 2.0])

    add_body_p(doc, "5. Smooth Cinematic Color Transitions (frontend/src/index.css):", bold=True)
    add_body_p(doc, "To prevent jarring flashes during theme changes, the body tag enforces a 0.25-second cubic-bezier transition:")
    add_code_block(doc,
"""body {
    background-color: var(--bg-page);
    color: var(--text-primary);
    transition: background-color 0.25s ease, color 0.25s ease;
}""")

    add_h3(doc, "5.5.2 Technical Justification & Benefits for Viva Examination")
    add_bullet_p(doc, "Zero DOM Re-rendering", "Because styling is governed by CSS variables rather than React re-renders, the entire theme flips in a single painting frame (less than 16 milliseconds) without re-mounting components.")
    add_bullet_p(doc, "High Energy Efficiency", "Dark mode significantly conserves battery power on modern OLED/AMOLED mobile screens during outdoor athletic stadium usage.")
    add_bullet_p(doc, "Accessibility Compliance", "Both light and dark color palettes conform strictly to WCAG 2.1 AA contrast ratios (greater than 4.5:1 for standard body text).")

    # =========================================================================
    # 5.6 MOBILE APP PWA & BOTTOM RESPONSIVE QR CONNECTION ARCHITECTURE
    # =========================================================================
    add_h2(doc, "5.6 Mobile App PWA & Responsive Local-Network QR Connection Architecture")
    add_body_p(doc, "To provide optimal usability on mobile smartphones and eliminate modal clutter on narrow viewports, the mobile application connection engine is engineered as an integrated, responsive bottom section (frontend/src/components/MobileAppSection.jsx):")
    add_bullet_p(doc, "1. Responsive Bottom Card Placement", "Relocated from an obstructive modal popup to an expansive, non-intrusive container positioned directly above the page footer. The container wraps gracefully across viewports from 320px mobile screens to 4K ultra-wide monitors.")
    add_bullet_p(doc, "2. Dynamic Hostname & IP Binding", "The component inspects window.location.hostname at runtime to automatically generate the appropriate QR code and direct URL (http://<host>:5173), ensuring seamless pairing over campus Wi-Fi or mobile hotspots without manual code changes.")
    add_bullet_p(doc, "3. 1-Click Clipboard Interaction", "Users can tap 'Copy Link' to capture the exact mobile access URL into their device clipboard, reinforced by visual confirmation checkmarks.")
    add_bullet_p(doc, "4. 3-Step PWA Installation Guide", "Educates users on launching the web client in Chrome/Safari and selecting 'Add to Home screen' / 'Install App', instantly converting the web application into an installable, standalone APK-like experience.")
    add_bullet_p(doc, "5. Smooth Scrolling Header Integration", "Clicking the '📱 Mobile App' button in the navigation header executes document.getElementById('mobile-app-section')?.scrollIntoView({ behavior: 'smooth' }), delivering a smooth, professional user navigation experience.")

    doc.add_page_break()

    # =========================================================================
    # 5.7 NETWORK SYSTEM & COMMUNICATION PIPELINE
    # =========================================================================
    add_h2(doc, "5.7 Network System & Communication Pipeline")
    add_body_p(doc, "The Sports Complex Management System operates as a decoupled, distributed client-server network architecture facilitating high-performance data exchange between browser/mobile clients and the Django server:")
    add_bullet_p(doc, "1. Client-Server Topology & Port Allocation", "The frontend application runs on Port 5173 (Vite ESM development server), while the backend REST API operates on Port 8000 (Django WSGI service). Cross-network client calls target http://127.0.0.1:8000/api/ or the local area network IP for mobile devices.")
    add_bullet_p(doc, "2. Cross-Origin Resource Sharing (CORS) Protocol", "Browser security strictly enforces cross-origin boundaries. Using django-cors-headers, the backend intercepts pre-flight OPTIONS requests and validates Access-Control-Allow-Origin, Access-Control-Allow-Methods (GET, POST, PUT, PATCH, DELETE, OPTIONS), and Access-Control-Allow-Headers (Authorization, Content-Type), preventing browser cross-site blocks.")
    add_bullet_p(doc, "3. Stateless RESTful HTTP Lifecycle", "Client actions initiate promise-based HTTP requests via Axios or Fetch API. Payloads are transmitted as serialized JSON objects. The backend deserializes and validates data via DRF Serializers, performs ACID-compliant ORM transactions on SQLite 3, and returns standard HTTP status codes (200 OK, 201 Created, 400 Bad Request, 401 Unauthorized, 403 Forbidden).")
    add_bullet_p(doc, "4. Real-Time Polling Synchronization (Heartbeat Engine)", "To broadcast live match scores and refresh role-targeted notification stacks without the fragile connection drops of WebSockets on campus proxies, App.jsx implements an automated 10-second polling interval (setInterval). This delivers low-latency match updates and instantaneous notification delivery across all concurrent user sessions.")
    add_bullet_p(doc, "5. Local Area Network (LAN) Hotspot Delivery", "MobileAppSection dynamically resolves window.location.hostname to construct live QR codes via api.qrserver.com, enabling mobile examiners and athletes to pair instantly over Wi-Fi without manual IP address entry.")

    # =========================================================================
    # 5.8 PAGE-TO-PAGE INTERCONNECTION & STATE ROUTING SYSTEM
    # =========================================================================
    add_h2(doc, "5.8 Page-to-Page Interconnection & State Routing System (Navigation Architecture)")
    add_body_p(doc, "The application is architectured as a modern Single Page Application (SPA). Rather than triggering disruptive full-page browser reloads, screen transitions and data passing are orchestrated through declarative top-level React state:")
    add_bullet_p(doc, "1. Centralized Master Tab Orchestration (frontend/src/App.jsx)", "App.jsx manages top-level activeTab, selectedCandidate, and previousTab states. View rendering is governed by conditional mounting (DashboardView, ScoreboardView, PlayersView, CandidateDetailPage, FeedbackView, TeamsView), ensuring instantaneous UI transitions with zero flicker.")
    add_bullet_p(doc, "2. Navigation Bar & Role-Based UI (frontend/src/components/Navbar.jsx)", "The header renders the classic sports complex brand, role badges, live search bar, mobile app scroll button, theme toggle, and unread notification bell. Menu clicks invoke setActiveTab(tabName) to switch views dynamically.")
    add_bullet_p(doc, "3. Search Popover to Dedicated Full-Page Candidate Dossier Connection", "Typing in the top search bar filters athletes, coaches, and teams in real-time. Clicking any search candidate triggers onSelectCandidate(candidate). App.jsx records the current tab in previousTab, sets selectedCandidate, and activates activeTab = 'candidate-detail', mounting the comprehensive CandidateDetailPage dossier view.")
    add_bullet_p(doc, "4. Breadcrumb History Preservation & Back Navigation", "CandidateDetailPage incorporates a clean '<- Back to Dashboard' breadcrumb button. Clicking it executes onBack(), safely restoring previousTab without losing filter states, scroll positions, or search parameters.")
    add_bullet_p(doc, "5. Cross-View Navigation Shortcuts", "Dashboard buttons directly route to 'scores' or 'players'. Candidate dossier action buttons route to 'feedback' (pre-populating candidate context) or 'attendance'. Inquiries submission dispatches system notifications and triggers onRefresh() to update the notification counter globally.")

    # =========================================================================
    # 5.9 COMPLETE BACKEND ARCHITECTURE & ROLE CONFIDENTIALITY ENGINE
    # =========================================================================
    add_h2(doc, "5.9 Complete Backend Architecture & Role Confidentiality Engine")
    add_body_p(doc, "The backend implements strict architectural separation of concerns through Django REST Framework layers and database-level query isolation:")
    add_bullet_p(doc, "1. MVC/MVT Layered Execution Flow", "Incoming requests pass sequentially through Security Middleware -> DefaultRouter URL dispatch -> ModelViewSet business logic -> Serializer data validation -> Django ORM execution -> SQLite 3 database persistence.")
    add_bullet_p(doc, "2. 16 Relational Models & Integrity Constraints", "The schema encompasses 16 interconnected models enforcing foreign key cascades, unique constraints (usernames, certificate codes), and atomic transaction safety.")
    add_bullet_p(doc, "3. Strict Role-Based Data Isolation & Privacy", "In FeedbackViewSet.get_queryset() and NotificationViewSet.get_queryset(), database queries are strictly partitioned by user role. Sensitive administrative grievances and director communications are completely shielded from Event Organizers, Coaches, and Players. Organizers and Athletes only receive inquiries and notifications specifically tagged to their role or broadcast to ALL.")
    add_bullet_p(doc, "4. Automated System Notification Signals", "Django ORM hooks automatically generate notifications upon key business events: Team Registration, Ground Booking Approvals, Equipment Checkouts, and Grievance Resolutions, ensuring all stakeholders are immediately informed.")

    # =========================================================================
    # 5.10 COMPLETE FRONTEND SYSTEM & COMPONENT HIERARCHY
    # =========================================================================
    add_h2(doc, "5.10 Complete Frontend System & Component Hierarchy")
    add_body_p(doc, "The user interface is structured in a modular, componentized hierarchy with unidirectional data flow (props passed down, events emitted up):")
    add_bullet_p(doc, "1. Root & Master Containers", "main.jsx initializes the React DOM root, while App.jsx orchestrates global polling, theme synchronization, user session state, and conditional tab views.")
    add_bullet_p(doc, "2. Modular View Components", "Individual functional areas are encapsulated in discrete components: Navbar, DashboardView, ScoreboardView, PlayersView, CandidateDetailPage, TournamentsView, TeamsView, BookingsView, EquipmentView, CertificatesView, AttendanceView, FeedbackView, and MobileAppSection.")
    add_bullet_p(doc, "3. Dynamic Sports-Specific Data Formatting Engine", "Helper functions dynamically render realistic sport metrics based on sport category: Cricket displays Career Runs (Avg, HS) and Wickets Taken (Econ); Football displays Goals Scored and Assists; Badminton displays Match Wins and Tournament Titles; Basketball displays Points and Rebounds. Generic conflicting labels (e.g. 'Runs / Goals') are completely eliminated.")

    doc.add_page_break()

    # =========================================================================
    # CHAPTER 6: TEST AND REPORT
    # =========================================================================
    add_h1(doc, "CHAPTER 6: TEST AND REPORT")
    add_h2(doc, "6.1 Testing Approach & Methodologies")
    add_body_p(doc, "Rigorous software testing was conducted across all layers of the Sports Complex Management System to ensure functional correctness, data integrity, security compliance, and user satisfaction:")
    add_bullet_p(doc, "1. Unit Testing", "Individual models, serializer validations, password hashing, and custom action endpoints were tested in strict isolation using the Django TestCase test harness.")
    add_bullet_p(doc, "2. Integration Testing", "Verification of multi-table database transactions, such as deducting equipment inventory upon admin approval and restoring stock when returned.")
    add_bullet_p(doc, "3. System Testing", "End-to-end execution of real user journeys: registering a candidate, scheduling a match, streaming live ball-by-ball updates, reserving a court, and downloading an authenticated certificate.")
    add_bullet_p(doc, "4. User Interface (UI) Testing", "Cross-browser and responsive testing across Google Chrome, Mozilla Firefox, Microsoft Edge, and Android mobile viewports, verifying theme responsiveness.")
    add_bullet_p(doc, "5. Database Testing", "Verification of foreign key cascading rules, unique constraint enforcement on usernames and certificate codes, and atomic transaction rollbacks upon validation failures.")
    add_bullet_p(doc, "6. Acceptance Testing", "Final verification testing against the initial BCA Sem-5 curriculum requirements, confirming 100% operational fulfillment.")

    add_h2(doc, "6.2 Comprehensive Test Report")
    add_body_p(doc, "Figure 6.1 illustrates the complete Software Testing and QA Execution Dashboard, summarizing overall test coverage, automated test suite execution, and the 100% pass verification matrix:")
    add_figure(doc, 'docs/diagrams/fig_testing_report.png', "Figure 6.1: Comprehensive Software Testing Execution Dashboard and Verification Matrix", 6.2)

    add_body_p(doc, "Table 6.1 documents 20 formal test cases executed on the application, detailing testing type, inputs, expected outcomes, actual results, and verification status:")

    test_data = [
        ("TC01", "User Registration", "Unit", "Valid username, email, password, role", "Account created, status 201", "Account created, status 201", "✔ Passed"),
        ("TC02", "Duplicate Registration", "Unit", "Existing username 'player_test'", "Error 400 Bad Request", "Error 400 Bad Request", "✔ Passed"),
        ("TC03", "Player Login", "Unit", "Valid username & password", "JWT access & refresh tokens issued", "JWT tokens issued successfully", "✔ Passed"),
        ("TC04", "Admin Login", "Unit", "Admin credentials", "JWT token with role: 'ADMIN'", "Token returned with ADMIN role", "✔ Passed"),
        ("TC05", "Invalid Credentials", "Unit", "Wrong password", "HTTP 401 Unauthorized", "HTTP 401 Unauthorized", "✔ Passed"),
        ("TC06", "Browse Sports List", "System", "GET /api/sports/", "List of active sports (Cricket, etc.)", "Returned sports array accurately", "✔ Passed"),
        ("TC07", "Player Profile Lookup", "System", "GET /api/players/1/", "Jersey no, fitness score, stats", "Accurate player stats returned", "✔ Passed"),
        ("TC08", "Live Score Update", "Integration", "New score '142/3 (16.2 ov)', commentary", "Match status LIVE & score updated", "Score & commentary updated live", "✔ Passed"),
        ("TC09", "Create Facility Booking", "Integration", "Badminton court, date, slot time", "Booking created with status PENDING", "Booking created with status PENDING", "✔ Passed"),
        ("TC10", "Approve Facility Booking", "Integration", "Admin approves booking slot", "Status changed to APPROVED", "Status changed to APPROVED", "✔ Passed"),
        ("TC11", "Equipment Issue Checkout", "Integration", "Request 2 bats, admin approves", "Available stock reduced by 2 (10->8)", "Stock reduced to 8 accurately", "✔ Passed"),
        ("TC12", "Equipment Return Checkin", "Integration", "Gear marked RETURNED", "Available stock replenished to 10", "Stock restored to 10 accurately", "✔ Passed"),
        ("TC13", "Valid Certificate Verify", "System", "Code: 'GTU-SCMS-2026-CHAMP-01'", "Verified: True & athlete details", "Verified: True returned with details", "✔ Passed"),
        ("TC14", "Invalid Certificate Verify", "System", "Code: 'INVALID-CODE-999'", "Verified: False, HTTP 404", "Verified: False, HTTP 404", "✔ Passed"),
        ("TC15", "Mark Squad Attendance", "System", "Player ID, Date, status PRESENT", "Attendance logged & included in stats", "Attendance logged accurately", "✔ Passed"),
        ("TC16", "Submit Support Inquiry", "System", "Ground grass trimming grievance", "Inquiry logged with status PENDING", "Inquiry logged with status PENDING", "✔ Passed"),
        ("TC17", "Admin Reply to Inquiry", "System", "Admin resolution & status RESOLVED", "Reply stored & status RESOLVED", "Reply stored & status RESOLVED", "✔ Passed"),
        ("TC18", "Dashboard Metrics API", "System", "GET /api/dashboard-stats/", "Totals: players, teams, matches", "All aggregate counts returned", "✔ Passed"),
        ("TC19", "Dark / Light Mode Toggle", "UI", "Click theme switch toggle", "CSS variables toggle theme colors", "Smooth theme transition rendered", "✔ Passed"),
        ("TC20", "Automated Test Harness", "Acceptance", "python manage.py test api", "14 tests executed in 28s - OK", "14 tests executed in 28s - OK", "✔ Passed"),
    ]
    create_table(doc, ["ID", "Test Case Description", "Type", "Input Test Data", "Expected Output", "Actual Result", "Status"], test_data, [0.6, 1.4, 0.7, 1.3, 1.2, 1.2, 0.6])

    doc.add_page_break()

    # =========================================================================
    # CHAPTER 7: CONCLUSION & FUTURE SCOPE
    # =========================================================================
    add_h1(doc, "CHAPTER 7: CONCLUSION & FUTURE SCOPE")
    add_h2(doc, "7.1 Conclusion")
    add_body_p(doc, "The Sports Complex Management System successfully fulfills all objectives set forth by the Gujarat Technological University (GTU) BCA Semester 5 minor project curriculum. The system delivers a fully operational, responsive, and secure platform that modernizes campus sports administration.")
    add_body_p(doc, "By replacing vulnerable paper files with a centralized Django REST Framework backend and interactive React / React Native frontends, the project achieves complete operational transparency: match scheduling conflicts are eliminated, athlete fitness and attendance records are immutably archived, inventory loss is mitigated through automatic stock deduction, and students enjoy instant access to live match scoreboards and authentic digital certificates.")
    add_body_p(doc, "The comprehensive test suite (14 automated test assertions passing with zero errors) confirms that the application is technically sound, stable, and ready for deployment in university campuses, sports academies, and recreational complexes.")

    add_h2(doc, "7.2 Future Scope")
    add_body_p(doc, "While the current system provides robust athletic administration, several cutting-edge enhancements can be incorporated in future iterations:")
    add_bullet_p(doc, "1. AI Player Performance Analytics", "Integrating Machine Learning models to analyze player stamina, strike rate, and injury probability based on biometric sensors and historical attendance data.")
    add_bullet_p(doc, "2. Real Payment Gateway Integration", "Integrating Razorpay, Stripe, or UPI gateways to facilitate paid facility hiring and tournament entry fees for external clubs.")
    add_bullet_p(doc, "3. Biometric / RFID Attendance", "Connecting hardware biometric scanners at arena gates to automatically log athlete arrival without manual coach entry.")
    add_bullet_p(doc, "4. Automated Video Highlights & Drone Cam", "Connecting automated camera feeds to broadcast live video streams alongside real-time scoreboards.")
    add_bullet_p(doc, "5. Automated SMS & WhatsApp Alerts", "Integrating Twilio or WhatsApp Business APIs to dispatch match schedule reminders and certificate links directly to students' phone numbers.")

    add_h2(doc, "7.3 References & Bibliography")
    add_bullet_p(doc, "1. React Official Documentation", "https://react.dev/")
    add_bullet_p(doc, "2. React Native & Expo Documentation", "https://docs.expo.dev/")
    add_bullet_p(doc, "3. Django Framework Documentation", "https://docs.djangoproject.com/en/6.1/")
    add_bullet_p(doc, "4. Django REST Framework Documentation", "https://www.django-rest-framework.org/")
    add_bullet_p(doc, "5. SimpleJWT Authentication Guidelines", "https://django-rest-framework-simplejwt.readthedocs.io/")
    add_bullet_p(doc, "6. SQLite Database Documentation", "https://www.sqlite.org/docs.html")
    add_bullet_p(doc, "7. PostgreSQL Official Documentation", "https://www.postgresql.org/docs/")
    add_bullet_p(doc, "8. MDN Web Docs (JavaScript, CSS, HTML5)", "https://developer.mozilla.org/")
    add_bullet_p(doc, "9. W3Schools Web Development Tutorials", "https://www.w3schools.com/")
    add_bullet_p(doc, "10. GTU BCA Minor Project Guidelines (Semester 5)", "Gujarat Technological University Official Syllabus & Examination Norms")

    # Save Word Document
    docx_path = "Sports_Complex_Management_Project_Report.docx"
    doc.save(docx_path)
    print(f"[OK] Word report generated: {docx_path}")

    # Convert to PDF via win32com (clean & non-blocking)
    pdf_path = "Sports_Complex_Management_Project_Report.pdf"
    print(f"[*] Converting Word report to PDF: {pdf_path}...")
    try:
        import win32com.client
        import pythoncom
        pythoncom.CoInitialize()
        word = win32com.client.DispatchEx("Word.Application")
        word.Visible = False
        word.DisplayAlerts = 0
        in_file = os.path.abspath(docx_path)
        out_file = os.path.abspath(pdf_path)
        doc_obj = word.Documents.Open(in_file, ReadOnly=True, ConfirmConversions=False)
        doc_obj.SaveAs2(out_file, FileFormat=17) # 17 = wdFormatPDF
        doc_obj.Close(False)
        word.Quit()
        print(f"[OK] Official PDF report generated successfully: {pdf_path}")
    except Exception as e:
        print(f"[!] PDF generation note: Word docx is ready ({docx_path}). PDF error: {e}")

if __name__ == '__main__':
    build_docx_and_pdf()
