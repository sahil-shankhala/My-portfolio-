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
        hp.text = "BCA SEM - (5)                                                    Sports Complex Management - 5W Architectural Guide"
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
    r1.font.bold = True
    r1.font.color.rgb = RGBColor(15, 23, 42)
    
    r2 = p.add_run(text)
    r2.font.name = 'Calibri'
    r2.font.size = Pt(10.5)
    r2.font.color.rgb = RGBColor(51, 65, 85)
    return p

def add_5w_box(doc, title, what_t, why_t, where_t, when_t, how_t):
    tbl = doc.add_table(rows=6, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False

    # Header
    cell_hdr = tbl.rows[0].cells[0]
    cell_hdr.merge(tbl.rows[0].cells[1])
    cell_hdr.text = title
    set_cell_background(cell_hdr, "1E3A8A")
    p = cell_hdr.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    for r in p.runs:
        r.font.name = 'Arial'
        r.font.size = Pt(11)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)
    set_cell_margins(cell_hdr, top=100, bottom=100, left=150, right=150)

    rows_data = [
        ("WHAT", what_t),
        ("WHY", why_t),
        ("WHERE", where_t),
        ("WHEN", when_t),
        ("WHO / HOW", how_t),
    ]

    for idx, (label, desc) in enumerate(rows_data):
        row = tbl.rows[idx + 1]
        c1, c2 = row.cells[0], row.cells[1]
        c1.text = label
        c2.text = desc
        
        bg_col = "F8FAFC" if idx % 2 == 1 else "FFFFFF"
        set_cell_background(c1, "EFF6FF")
        set_cell_background(c2, bg_col)

        p1 = c1.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p1.runs:
            r.font.name = 'Arial'
            r.font.size = Pt(9.5)
            r.font.bold = True
            r.font.color.rgb = RGBColor(30, 58, 138)

        p2 = c2.paragraphs[0]
        p2.paragraph_format.line_spacing = 1.15
        for r in p2.runs:
            r.font.name = 'Calibri'
            r.font.size = Pt(10)
            r.font.color.rgb = RGBColor(15, 23, 42)

        set_cell_margins(c1, top=80, bottom=80, left=100, right=100)
        set_cell_margins(c2, top=80, bottom=80, left=120, right=120)

    # Column widths: 1.5 in and 5.2 in
    for r in tbl.rows:
        r.cells[0].width = Inches(1.3)
        if len(r.cells) > 1:
            r.cells[1].width = Inches(5.4)

    doc.add_paragraph().paragraph_format.space_after = Pt(10)

def add_code_block(doc, code_text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.left_indent = Inches(0.2)
    run = p.add_run(code_text)
    run.font.name = 'Consolas'
    run.font.size = Pt(9.5)
    run.font.color.rgb = RGBColor(30, 41, 59)

def generate_5w_pdf():
    print("[*] Generating 5W Theory Word Document...")
    doc = docx.Document()
    add_header_footer(doc)

    # Title Page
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
    r = sub_p.add_run("Bachelor of Computer Applications (BCA) - Semester 5\nAcademic Viva & Architectural Handbook:")
    r.font.name = "Calibri"
    r.font.size = Pt(13)
    r.italic = True
    r.font.color.rgb = RGBColor(71, 85, 105)

    proj_p = doc.add_paragraph()
    proj_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    proj_p.paragraph_format.space_after = Pt(36)
    r = proj_p.add_run("SPORTS COMPLEX MANAGEMENT SYSTEM\nCOMPLETE 5W ARCHITECTURAL THEORY\n")
    r.font.name = "Arial Black"
    r.font.size = Pt(20)
    r.font.bold = True
    r.font.color.rgb = RGBColor(37, 99, 235)

    desc_p = doc.add_paragraph()
    desc_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    desc_p.paragraph_format.space_after = Pt(40)
    r = desc_p.add_run("In-Depth 5W Analysis (What, Why, Where, When, Who/How) for API, Frontend, Backend,\nPage Transitions, Page Redirections, Database ORM, JWT Security & Viva Q&A")
    r.font.name = "Calibri"
    r.font.size = Pt(12)
    r.font.color.rgb = RGBColor(100, 116, 139)

    info_p = doc.add_paragraph()
    info_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    info_p.paragraph_format.space_before = Pt(30)
    info_p.paragraph_format.space_after = Pt(18)
    r = info_p.add_run("PREPARED BY CANDIDATES:\n")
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

    # Introduction to 5W Framework
    add_h1(doc, "THE 5W ARCHITECTURAL FRAMEWORK")
    add_body_p(doc, "In modern software engineering and academic project viva evaluations, the '5W Framework' represents the foundational inquiry methodology used by external examiners and software architects to evaluate a full-stack system:")
    add_bullet_p(doc, "1. WHAT", "Defines the precise technical definition, design pattern, and conceptual nature of the module.")
    add_bullet_p(doc, "2. WHY", "Explains the architectural justification, technical advantages, and why alternatives were discarded.")
    add_bullet_p(doc, "3. WHERE", "Locates the exact implementation within the project directory, source code files, and network layers.")
    add_bullet_p(doc, "4. WHEN", "Triggers the execution lifecycle, runtime conditions, and event-driven schedules.")
    add_bullet_p(doc, "5. WHO / HOW", "Identifies the user actor or automated agent initiating the event, and explains the step-by-step internal execution mechanism.")

    doc.add_paragraph().paragraph_format.space_after = Pt(10)

    # 1. API
    add_5w_box(
        doc,
        "1. REST API (Application Programming Interface)",
        "API (Application Programming Interface) is a standardized communication bridge between two software systems. Our project utilizes RESTful APIs transmitting serialized JSON (JavaScript Object Notation) payloads over HTTP/HTTPS protocols using standard HTTP verbs: GET (fetch data), POST (create data), PUT/PATCH (update data), and DELETE (remove data).",
        "1. Decoupled Architecture: Separating frontend and backend allows the same Django REST API to serve our React Web Portal, our React Native (Expo) Mobile App, and external verification endpoints without duplicate code.\n2. Bandwidth Efficiency: Unlike traditional websites that re-download entire HTML pages on every click, REST APIs only transmit lightweight raw JSON data (a few kilobytes), making the app lightning fast.\n3. Statelessness: Each request contains all information needed to process it, reducing server memory overhead.",
        "• Backend REST Routing: backend/api/urls.py (using DefaultRouter) and backend/api/views.py (ModelViewSets for matches, players, bookings, equipment, certificates).\n• Frontend REST Consumer: frontend/src/api.js (Axios HTTP client configured to connect to http://localhost:8000/api/).",
        "• When the user loads the dashboard (GET /api/dashboard-stats/).\n• When a scorer pushes live scores (POST /api/matches/{id}/update_score/).\n• When an athlete books a turf slot (POST /api/bookings/).\n• When a certificate QR code is scanned for verification (GET /api/certificates/verify/?code=...).",
        "Initiated by the React Web Client, Expo Mobile App, or External QR Scanner. Axios dispatches an HTTP request -> Django urls.py routes it -> views.py executes business logic -> Django ORM queries SQLite/PostgreSQL -> serializers.py converts model instances to JSON -> client receives status code 200/201 and renders UI."
    )

    # 2. Frontend
    add_5w_box(
        doc,
        "2. FRONTEND (React.js 19 & Single Page Application)",
        "The Frontend is the Presentation Layer that runs directly inside the client's web browser or mobile device screen. We engineered the frontend using React.js 19, Vite, and Modern CSS custom variables, implementing a Single Page Application (SPA) architecture.",
        "1. Virtual DOM (Document Object Model): React maintains an in-memory Virtual DOM. When match scores or booking statuses update, React only re-renders the specific modified DOM node, preventing full-screen flashing.\n2. Component Reusability: Common UI widgets (Navbar, Scorecard, PlayerCard, BookingTable, Modals) are created once and reused across multiple views.\n3. Native Mobile Portability: Component logic seamlessly translates to React Native (Expo SDK 58) for mobile smartphones.",
        "• frontend/src/App.jsx (Master state container & tab manager).\n• frontend/src/components/ScoreboardView.jsx (Live match scores & ball-by-ball commentary).\n• frontend/src/components/PlayersView.jsx (Player directory & fitness index).\n• frontend/src/components/GroundBookingsView.jsx (Turf reservation slots).\n• frontend/src/components/CertificatesView.jsx (Verifiable certificate renderer).\n• frontend/src/components/FeedbackView.jsx (Inquiries & grievances portal).",
        "Executes immediately when the user navigates to http://localhost:5173. The compiled JavaScript bundle is downloaded and executes inside the client's browser V8 engine.",
        "Used by Athletes, Coaches, Sports Officers, and General Visitors. React State Hooks (useState, useEffect) track component variables. When new score data arrives via polling, setMatches() triggers an instantaneous Virtual DOM patch."
    )

    # 3. Backend
    add_5w_box(
        doc,
        "3. BACKEND (Python 3.14 & Django REST Framework)",
        "The Backend is the Server-Side Engine and Business Logic Layer. We utilized Python 3.14 and Django 6.1 paired with Django REST Framework (DRF 3.18) to execute data validation, business rules, and security enforcement.",
        "1. Enterprise Security: Built-in protection against SQL Injection, Cross-Site Scripting (XSS), Cross-Site Request Forgery (CSRF), and PBKDF2 password cryptographic hashing.\n2. Rapid Prototyping: Django's 'batteries-included' philosophy provides an automated Admin Dashboard (/admin/), robust ORM, and schema migrations out of the box.\n3. Python Scalability: Enables future machine learning integration (injury prediction, athletic talent scouting) without switching languages.",
        "• backend/sports_backend/settings.py (Global server config, CORS, JWT parameters).\n• backend/api/models.py (14 relational database schemas).\n• backend/api/views.py (API controllers, ModelViewSets, and custom business actions).\n• backend/api/serializers.py (Data serialization and validation rules).",
        "Runs continuously 24/7 as a background service (python manage.py runserver 0.0.0.0:8000), listening on TCP port 8000 for incoming client HTTP requests.",
        "Managed by the Sports Administration. When a request arrives, Django's WSGI/ASGI handler processes middleware -> authenticates JWT token -> calls the corresponding ViewSet function -> executes database transactions -> returns JSON."
    )

    # 4. Page Transition
    add_5w_box(
        doc,
        "4. PAGE TRANSITION (Zero-Reload UI Switching)",
        "Page Transition refers to the smooth switching of views or screens within the application (e.g., navigating from Live Scoreboard to Ground Bookings or Player Details) without triggering a browser-level page reload.",
        "1. Instantaneous Response: Eliminates the blank white screen flicker common in traditional multi-page websites. Views switch in under 20 milliseconds.\n2. Preserved Application State: The user's active login token, unread notification count, selected dark/light theme, and search filters remain preserved in memory during transitions.\n3. Native-App Feel: Delivers a fluid mobile-app user experience on both desktops and smartphones.",
        "frontend/src/App.jsx lines 220-300, implemented via conditional component mounting:\n{activeTab === 'scores' && <ScoreboardView ... />}\n{activeTab === 'players' && <PlayersView ... />}\n{activeTab === 'bookings' && <GroundBookingsView ... />}",
        "Triggers instantly when the user clicks any navigation pill on the top tab bar (Dashboard, Scoreboard, Players, Teams, Tournaments, Attendance, Bookings, Equipment, Certificates, Notices, Feedback).",
        "Executed by React's internal Virtual DOM reconciler. The navigation click triggers setActiveTab(tabId). React updates the activeTab state variable, causing the old component to unmount and the new component to mount in milliseconds without any network latency."
    )

    # 5. Page Redirection
    add_5w_box(
        doc,
        "5. PAGE REDIRECTION & ROLE GUARDS",
        "Page Redirection is the automated routing of users to specific screens or workflows based on their Authentication Status and Access Role (Admin, Coach, Player, Organizer), while preventing unauthorized access to restricted views.",
        "1. Security & Privilege Separation: A student player must not be allowed to approve equipment checkout, reschedule tournaments, or approve ground bookings.\n2. Seamless User Flow: Immediately after successful login, users are routed to their role-specific dashboard, and when logged out, secure sessions are immediately flushed.",
        "• Frontend Role Guards: Inside App.jsx and components (e.g., {user?.role === 'ADMIN' && <button>Approve</button>}).\n• Login Modal: frontend/src/components/LoginModal.jsx.\n• Backend Permission Classes: Restricting endpoints using permissions.IsAdminUser or custom role checks.",
        "• When an unauthenticated user attempts to perform a restricted action (triggers Login Modal).\n• When a user submits login credentials (redirects into logged-in dashboard view).\n• When the user clicks 'Logout' (clears localStorage and resets active view).",
        "Controlled by React State and Axios Request Interceptors. If a request returns HTTP 401 Unauthorized, the frontend intercepts the error, clears invalid credentials, and redirects the user to the login dialog."
    )

    # 6. Database & ORM
    add_5w_box(
        doc,
        "6. DATABASE & DJANGO ORM (Object-Relational Mapping)",
        "The Database layer provides persistent, ACID-compliant relational storage. Django's Object-Relational Mapping (ORM) is a design abstraction that allows developers to interact with SQL database tables purely using Python classes and object-oriented syntax rather than raw SQL strings.",
        "1. Total SQL Injection Defense: The ORM automatically sanitizes all parameters, preventing SQL injection vulnerabilities.\n2. Database Portability: We can switch from development SQLite 3 to enterprise PostgreSQL or MySQL in production by changing a single line in settings.py without altering application code.\n3. Automatic Schema Migrations: python manage.py makemigrations automatically converts Python class modifications into SQL schema alter commands.",
        "• backend/api/models.py (14 Relational Models: UserProfile, Sport, Team, PlayerDetail, Tournament, Match, Attendance, FacilityBooking, Equipment, EquipmentIssue, Certificate, Notification, Feedback).\n• Physical file: backend/db.sqlite3.",
        "Executes whenever any read or write event occurs: user login, match score update, attendance logging, facility reservation, equipment issuance, or certificate verification.",
        "Executed by Django's SQL Query Compiler. Python code like Match.objects.filter(status='LIVE') is compiled into SELECT * FROM api_match WHERE status = 'LIVE' and executed against the database engine."
    )

    # 7. JWT Authentication
    add_5w_box(
        doc,
        "7. JWT AUTHENTICATION (JSON Web Token Stateless Security)",
        "JSON Web Token (JWT) is a cryptographically signed, URL-safe data transfer format consisting of three parts: Header (algorithm), Payload (user claims and role), and Cryptographic Signature (HMAC SHA-256).",
        "1. Stateless Scaling: Traditional sessions require the server to store session files in RAM for thousands of users. With JWT, the server stores nothing in RAM; it simply validates the token's signature.\n2. Universal Cross-Platform Token: A single JWT token authenticates requests from our React web application, Expo mobile app, and CLI testing tools.",
        "• Backend: rest_framework_simplejwt in backend/sports_backend/settings.py and backend/api/views.py (CustomLoginView).\n• Frontend: Stored in browser localStorage under 'sports_token' and attached to every Axios HTTP request header via Bearer authorization.",
        "• Generated at login: POST /api/auth/login/ returns { access, refresh, user }.\n• Validated on every subsequent API call.\n• Automatically renewed using TokenRefreshView.",
        "Managed by SimpleJWT and Axios Request Interceptors. The client transmits Authorization: Bearer <token>. The backend decodes the token using its SECRET_KEY, promotes the user to request.user, and grants or denies access."
    )

    # 8. Live Scoreboard Polling
    add_5w_box(
        doc,
        "8. LIVE SCOREBOARD & POLLING ENGINE",
        "The Live Scoreboard is a real-time data streaming engine that continuously delivers ball-by-ball commentary, runs, overs, wickets, goals, and points to all connected screens without requiring manual browser refreshes.",
        "1. Fan & Athlete Engagement: Students, faculty, and off-campus spectators can follow inter-college tournament finals in real-time on their phones or laptops.\n2. Elimination of Whiteboard Scoring: Replaces manual paper/chalk scoring with a centralized digital broadcast visible across the entire campus.",
        "• Backend: backend/api/views.py (update_score action updating score_team_a, score_team_b, current_detail, and prepending commentary events).\n• Frontend: frontend/src/components/ScoreboardView.jsx and App.jsx background interval timer.",
        "A background timer triggers every 15 seconds: sportsAPI.getMatches().then(res => setMatches(res.data)). When a scorer pushes an update, it appears on all devices within the next polling window.",
        "The Scorekeeper or Coach inputs live ball data -> backend persists it in api_match table -> client polling interval retrieves latest JSON -> React Virtual DOM detects differences and smoothly updates the score cards."
    )

    doc.add_page_break()

    # Viva Questions and Answers
    add_h1(doc, "EXTERNAL EXAMINER VIVA QUESTIONS & MODEL ANSWERS")
    add_body_p(doc, "Below are the top 10 rapid-fire questions frequently posed by Gujarat Technological University (GTU) external examiners during BCA project viva examinations:")

    viva_qa = [
        ("Q1: What is the main architectural difference between a traditional web app and your React SPA?",
         "Answer: In traditional web applications (like classic PHP/JSP), every link click or form submission causes the browser to reload the entire HTML page from the server. In our React Single Page Application (SPA), the HTML shell loads only once. All subsequent page transitions and data exchanges happen asynchronously via REST APIs transmitting JSON. React's Virtual DOM selectively updates only the affected screen elements, resulting in instantaneous view switching without screen flickering."),
        
        ("Q2: Why did you choose Django REST Framework instead of Node.js / Express or PHP?",
         "Answer: Django provides a 'batteries-included' enterprise architecture with high built-in security (automatic protection against SQL Injection, CSRF, and XSS). It features an integrated ORM, automatic schema migrations, and a production-ready Admin Dashboard. Furthermore, developing in Python positions our sports complex platform for future machine learning expansions such as player injury prediction and automated talent analytics."),

        ("Q3: How does your application implement Role-Based Access Control (RBAC)?",
         "Answer: We defined four distinct user roles in UserProfile: ADMIN, COACH, PLAYER, and ORGANIZER. At the backend level, DRF views enforce role permissions so that only ADMINs can approve bookings or onboard candidates. At the frontend level, the UI dynamically displays or hides action buttons based on the user's role stored in their decoded JWT payload."),

        ("Q4: What is an ORM and what are its concrete advantages in your project?",
         "Answer: ORM stands for Object-Relational Mapping. It acts as an abstraction layer between Python object-oriented code and relational SQL tables. In our project, instead of writing fragile raw SQL queries like 'SELECT * FROM matches WHERE status=LIVE', we write 'Match.objects.filter(status=LIVE)'. This completely prevents SQL injection attacks, automatically manages table relationships via Foreign Keys, and allows us to switch from SQLite to PostgreSQL without modifying application logic."),

        ("Q5: How does the Digital Certificate Verification feature work?",
         "Answer: When a tournament concludes, the system generates a verifiable digital certificate featuring a cryptographic UUID (e.g., 'GTU-SCMS-2026-CHAMP-01') and an embedded QR code. Any external entity, college authority, or employer can scan the QR code or enter the UUID on our public verification endpoint (/api/certificates/verify/?code=...). The server searches the database and returns the validated recipient name, tournament title, achievement rank, and issuance date."),

        ("Q6: How does the live scoreboard stream real-time updates to students?",
         "Answer: The application utilizes an automated client-side polling engine configured inside React's useEffect hook. Every 15 seconds, a lightweight background API call fetches updated match scores and commentary arrays. When the scorer submits a new ball or goal event, the server updates the match record, and the React state automatically triggers an in-place Virtual DOM update on all viewing clients."),

        ("Q7: How is sports equipment inventory prevented from being over-allocated?",
         "Answer: In backend/api/views.py, the EquipmentIssueViewSet enforces transactional stock checks. When an administrator approves an equipment issuance request, the system verifies that available_quantity is greater than or equal to the requested quantity. It then atomically deducts the issued quantity from the total stock. When the gear is returned, the system automatically replenishes the available stock back to its original count."),

        ("Q8: What testing methodologies did you implement to verify project reliability?",
         "Answer: We established an automated test suite in backend/api/tests.py utilizing Django's TestCase framework. We wrote 14 comprehensive unit and integration tests covering user registration, duplicate email rejection, JWT authentication, score updates, facility slot approvals, stock deductions, and certificate verification. All 14 tests execute and pass with 100% success in 28 seconds."),

        ("Q9: What is the purpose of CORS headers in your project?",
         "Answer: CORS stands for Cross-Origin Resource Sharing. Because our frontend web application runs on port 5173 (Vite), our mobile app runs on port 8081 (Expo), and our Django API server runs on port 8000, modern web browsers would block cross-origin HTTP requests by default for security. We configured django-cors-headers in Django settings to safely authorize requests originating from our development client origins."),

        ("Q10: What future enhancements can be added to this system?",
         "Answer: 1. AI-powered athletic performance and stamina analytics based on wearable fitness sensor data.\n2. Integration of online payment gateways (Razorpay / UPI) for paid facility rentals and tournament entrance fees.\n3. RFID / Biometric arena turnstile integration for automated physical attendance logging.\n4. Automated drone camera streaming alongside the live digital scoreboard.")
    ]

    for q, a in viva_qa:
        add_h3(doc, q)
        add_body_p(doc, a)

    # Save Word Document
    docx_path = "Sports_Complex_5W_Architecture_Theory.docx"
    doc.save(docx_path)
    print(f"[OK] 5W Word Document created: {docx_path}")

    # Convert to PDF
    pdf_path = "Sports_Complex_5W_Architecture_Theory.pdf"
    print(f"[*] Converting to PDF: {pdf_path}...")
    try:
        from docx2pdf import convert
        convert(docx_path, pdf_path)
        print(f"[OK] 5W Theory PDF generated successfully: {pdf_path}")
    except Exception as e:
        print(f"[!] docx2pdf error: {e}")

if __name__ == '__main__':
    generate_5w_pdf()
