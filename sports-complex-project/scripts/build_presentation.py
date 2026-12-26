import os
import sys
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE_TYPE
import win32com.client

TEMPLATE_PATH = r"C:\Users\DELL\.gemini\antigravity\brain\15150c01-2708-4b96-be2b-93786e6e83f1\.user_uploaded\media_1793561903299_c773d052.pptx"
OUTPUT_PPTX = os.path.abspath("Sports_Complex_Management_System_Presentation.pptx")
OUTPUT_PDF = os.path.abspath("Sports_Complex_Management_System_Presentation.pdf")
DIAGRAMS_DIR = os.path.abspath("docs/diagrams")

# Complete 73 Slide Data Mapping
SLIDES_DATA = [
    # 1. Title Slide handled specially
    {},
    # 2. Roadmap
    {
        "title": "Presentation Roadmap",
        "badge": "PROJECT OVERVIEW",
        "bullets": [
            "•  Chapter 1 — Introduction, description, purpose, objectives and scope",
            "•  Chapter 2 — Survey of modern technology stack (React 19, Django, SQLite, Docker)",
            "•  Chapter 3 — Requirements analysis, feasibility study and system diagrams",
            "•  Chapter 4 & 5 — Implementation: operations portal, live scoreboard and module screens",
            "•  Chapter 6 & 7 — Software testing, conclusion, future scope and references"
        ]
    },
    # 3. Intro
    {
        "title": "Introduction",
        "badge": "CHAPTER 1 • PROJECT BACKGROUND",
        "bullets": [
            "•  Collegiate sports facilities and athletics clubs are vital for student fitness and campus life.",
            "•  Athletic administration traditionally relies on manual registers, paper forms and scattered notices.",
            "•  The Sports Complex Management System unites all athletics workflows into one digital portal.",
            "•  Athletes, coaches, organizations and officers manage schedules, matches and facilities centrally."
        ]
    },
    # 4. Project Description
    {
        "title": "Project Description",
        "badge": "CHAPTER 1 • PROJECT BACKGROUND",
        "bullets": [
            "•  The system is an end-to-end sports facility, match tracking and athletic administration web portal.",
            "•  Features real-time match scoring with ball-by-ball commentary and tournament fixtures.",
            "•  Provides club roster management, coach appointments, ground bookings and equipment issuance.",
            "•  Includes verifiable digital merit certificates and gate entry passes with secure QR verification."
        ]
    },
    # 5. Purpose
    {
        "title": "Purpose of the Project",
        "badge": "CHAPTER 1 • PURPOSE",
        "bullets": [
            "•  Eliminate paper-based booking conflicts and manual roster tracking across campus sports facilities.",
            "•  Provide real-time transparency for match scores, league standings and team rankings.",
            "•  Automate equipment inventory allocation, gear returns and damage condition logging.",
            "•  Empower coaches with round-figure match attendance recording and player biometric fitness tracking."
        ]
    },
    # 6. Objectives
    {
        "title": "Main Objectives",
        "badge": "CHAPTER 1 • OBJECTIVES",
        "bullets": [
            "•  Deliver a responsive modern web portal accessible on desktop, tablet and mobile smartphones.",
            "•  Implement strict Role-Based Access Control (Admin, Coach, Athlete, Organization) with JWT.",
            "•  Provide an interactive live scoreboard engine for Cricket, Football, Basketball and Badminton.",
            "•  Support facility ground reservations with automated clash detection and conflict prevention.",
            "•  Package the complete application in Docker containers for 100% plug-and-play portability."
        ]
    },
    # 7. Scope
    {
        "title": "Project Scope",
        "badge": "CHAPTER 1 • SCOPE",
        "bullets": [
            "•  Athletic operations: candidate registration, multi-sport teams, squads, and player profiles.",
            "•  Competition management: league tournaments, fixture scheduling, and live ball-by-ball scores.",
            "•  Facility & logistics: floodlit ground bookings, sports equipment inventory and issue tracking.",
            "•  Administrative controls: coach appointments, approval queues, broadcast alerts and audit logs.",
            "•  Deployment scope: multi-container Dockerized architecture with Nginx reverse proxy."
        ]
    },
    # 8. Problem Def
    {
        "title": "Problem Definition",
        "badge": "CHAPTER 1 • REQUIREMENT ANALYSIS",
        "bullets": [
            "•  Double booking of campus grounds and turf slots due to fragmented offline booking registers.",
            "•  Delayed tournament score updates and lack of live ball-by-ball visibility for spectators.",
            "•  Lost or damaged sports equipment without accountable issue-and-return tracking records.",
            "•  Inaccurate athletic attendance tracking without verifiable match participation history."
        ]
    },
    # 9. Proposed Solution
    {
        "title": "Proposed Solution",
        "badge": "CHAPTER 1 • PROPOSED SYSTEM",
        "bullets": [
            "•  A centralized, high-performance web platform built on React 19 and Django REST Framework.",
            "•  Interactive live scoreboard with instant status badges, commentary streams and win probability.",
            "•  Integrated ground scheduling engine enforcing time-slot validation and approval workflows.",
            "•  Accountable equipment inventory ledger tracking quantity in-stock, checked out and under repair."
        ]
    },
    # 10. System Comparison (Split Col)
    {
        "title": "Existing Approach and Proposed Approach",
        "badge": "SYSTEM COMPARISON",
        "col1_title": "Legacy Manual Difficulties",
        "col1_bullets": [
            "•  Handwritten logbooks and paper registers for ground reservations and attendance.",
            "•  Noticeboard paper scorecards updated hours or days after match completion.",
            "•  Manual paper certificates vulnerable to tampering, loss and forgery."
        ],
        "col2_title": "Sports Complex Portal Approach",
        "col2_bullets": [
            "•  Cloud-ready automated reservation engine with conflict validation and approval status.",
            "•  Real-time digital scoreboard with ball-by-ball commentary and auto run-rate math.",
            "•  Cryptographically verifiable PDF certificates with embedded UUID and QR verification."
        ]
    },
    # 11. Benefits
    {
        "title": "Benefits of the System",
        "badge": "PROJECT BENEFITS",
        "bullets": [
            "•  Operational efficiency: reduces administrative workload by 70% through automated workflows.",
            "•  Zero scheduling conflicts: algorithmic time-slot validation prevents double ground bookings.",
            "•  Accountability: every equipment loan and gate pass is mapped to a specific athlete ID.",
            "•  100% Portability: runs seamlessly on any machine via Docker with zero dependency hell."
        ]
    },
    # 12. Stakeholders
    {
        "title": "Intended Users",
        "badge": "PROJECT STAKEHOLDERS",
        "bullets": [
            "•  Athletes / Students: browse match fixtures, view live scores, request gear and download passes.",
            "•  Coaches & Trainers: manage squads, submit player ratings, track attendance and tactics.",
            "•  Sports Organizations: charter athletic clubs, sponsor tournaments and reserve grounds.",
            "•  Sports Director / Admin: overall complex governance, approval queues and facility administration."
        ]
    },
    # 13. Survey of Tech
    {
        "title": "Survey of Technology",
        "badge": "CHAPTER 2 • TECHNOLOGY OVERVIEW",
        "bullets": [
            "•  Frontend: React 19, Vite build tool, Lucide React icons, and modern responsive CSS3.",
            "•  Backend: Python 3.12, Django 5.x and Django REST Framework with SimpleJWT security.",
            "•  Database: SQLite3 relational database with automated migrations and seed datasets.",
            "•  DevOps & Containerization: Docker, Docker Compose and Nginx Alpine reverse proxy."
        ]
    },
    # 14. Frontend Tech (Split Col)
    {
        "title": "Frontend Technologies",
        "badge": "CHAPTER 2 • FRONTEND",
        "col1_title": "React 19 & Vite",
        "col1_bullets": [
            "•  Component-based Single Page Application architecture with fast hot module replacement.",
            "•  Declarative UI state management for live scoreboard feeds and modal dialogues."
        ],
        "col2_title": "Modern CSS & Lucide Icons",
        "col2_bullets": [
            "•  CSS3 custom properties supporting dark/light mode and mobile responsive breakpoints.",
            "•  Over 50+ lightweight vector SVG icons for sports equipment, trophies and user badges."
        ]
    },
    # 15. HTML5
    {
        "title": "HTML5 & Semantic Structure",
        "badge": "FRONTEND TECHNOLOGY",
        "bullets": [
            "•  Utilizes modern HTML5 semantic elements (<header>, <nav>, <main>, <section>, <article>).",
            "•  Provides accessible form controls, clean viewport meta tags and touch-friendly targets.",
            "•  Embeds QR code images, responsive video players and modal overlay backdrops cleanly.",
            "•  Ensures SEO readiness and fast Document Object Model (DOM) rendering in modern browsers."
        ]
    },
    # 16. CSS3
    {
        "title": "CSS3 & Responsive Design",
        "badge": "FRONTEND TECHNOLOGY",
        "bullets": [
            "•  Comprehensive mobile-first design using fluid CSS Grid (minmax(min(100%, 340px), 1fr)).",
            "•  CSS media queries tailored for smartphones (< 480px), tablets (< 768px) and desktop screens.",
            "•  Horizontal touch-scroll wrappers for wide attendance sheets and equipment tables.",
            "•  Smooth CSS transitions, pulse animations for LIVE matches, and frosted glass backdrops."
        ]
    },
    # 17. JavaScript & React 19
    {
        "title": "JavaScript & React 19 Architecture",
        "badge": "FRONTEND TECHNOLOGY",
        "bullets": [
            "•  Built with modern ECMAScript (ES6+) asynchronous promises, async/await and array pipelines.",
            "•  React 19 Hooks (useState, useEffect, useMemo, useRef) for reactive real-time data binding.",
            "•  Axios HTTP client with automatic JWT token attachment and 401 refresh interceptors.",
            "•  Optimistic UI updates for coach appointments and team roster modifications."
        ]
    },
    # 18. Design System
    {
        "title": "Design System & Custom Properties",
        "badge": "FRONTEND TECHNOLOGY",
        "bullets": [
            "•  Centralized CSS variable tokens (--bg-page, --bg-card, --accent-primary, --text-primary).",
            "•  One-click dark and light theme switching with seamless contrast adaptation.",
            "•  Visual hierarchy enhanced with typography from Google Fonts (Plus Jakarta Sans, Cinzel).",
            "•  Component-level micro-interactions including button elevation, badges and glowing borders."
        ]
    },
    # 19. Backend Python
    {
        "title": "Backend Technology: Python & Django",
        "badge": "CHAPTER 2 • BACKEND",
        "bullets": [
            "•  Python 3.12 provides clean, readable, high-level object-oriented programming.",
            "•  Django 5.x provides a battle-tested Model-View-Controller / Model-View-Template framework.",
            "•  Django REST Framework (DRF) serializes complex relational models into clean RESTful JSON.",
            "•  Custom permissions (IsTeamManagerOrReadOnly, IsAdminOrReadOnly) enforce security rules."
        ]
    },
    # 20. Database SQLite
    {
        "title": "Database: Relational Architecture",
        "badge": "CHAPTER 2 • DATABASE",
        "bullets": [
            "•  Normalized relational schema (3NF) ensuring referential integrity and zero data anomalies.",
            "•  SQLite3 provides a self-contained, serverless zero-configuration ACID database.",
            "•  Foreign Key cascades link Users -> PlayerDetails -> Teams -> Sports -> Tournaments.",
            "•  Ready for seamless production deployment to PostgreSQL or MySQL via Django DATABASES config."
        ]
    },
    # 21. Docker Containerization
    {
        "title": "Containerization: Docker & Compose",
        "badge": "CHAPTER 2 • DEPLOYMENT ENVIRONMENT",
        "bullets": [
            "•  Multi-container Docker setup packaging the entire stack into isolated lightweight containers.",
            "•  Backend container runs Python 3.12-slim with automated migrations and seed verification.",
            "•  Frontend container utilizes multi-stage Node build and high-performance Nginx Alpine.",
            "•  Host volume binding ensures persistent database storage across container rebuilds."
        ]
    },
    # 22. Dev Environment
    {
        "title": "Development Tools & Environment",
        "badge": "CHAPTER 2 • DEVELOPMENT ENVIRONMENT",
        "bullets": [
            "•  Visual Studio Code used for polyglot development across Python, JavaScript and CSS.",
            "•  Git version control with modular feature branching and commit tracking.",
            "•  Postman and Thunder Client used for RESTful API endpoint testing and JSON contract validation.",
            "•  Vite development server providing sub-millisecond hot module replacement (HMR)."
        ]
    },
    # 23. App Flow
    {
        "title": "How the Technology Stack Works",
        "badge": "APPLICATION FLOW",
        "bullets": [
            "•  1. Client browser or smartphone visits the portal on port 5173 (Nginx Alpine).",
            "•  2. Nginx serves minified static assets and proxies '/api/' requests to backend container.",
            "•  3. Django REST API validates JWT Bearer tokens and processes business logic.",
            "•  4. Django ORM performs indexed SQL queries against the relational database engine.",
            "•  5. JSON payloads stream back to React UI for instant rendering without full-page reloads."
        ]
    },
    # 24. Requirement Analysis
    {
        "title": "Requirement Analysis",
        "badge": "CHAPTER 3 • SYSTEM REQUIREMENTS",
        "bullets": [
            "•  Requirement analysis defines functional capabilities, hardware constraints and performance SLAs.",
            "•  Covers stakeholder needs for Athletes, Certified Coaches, Sports Organizations and Admins.",
            "•  Evaluates system integration, database transaction volume and network throughput.",
            "•  Provides clear acceptance criteria for collegiate tournament operations and compliance."
        ]
    },
    # 25. Hardware
    {
        "title": "Hardware Requirements",
        "badge": "CHAPTER 3 • HARDWARE",
        "bullets": [
            "•  Server / Host Machine: Intel Core i3 / AMD Ryzen 3 or higher processor.",
            "•  Memory: 4 GB RAM minimum (8 GB recommended for simultaneous Docker containers).",
            "•  Storage: 500 MB free disk space for application files, images and database records.",
            "•  Client Devices: Any modern laptop, desktop PC, tablet, or smartphone with internet/LAN."
        ]
    },
    # 26. Software
    {
        "title": "Software Requirements",
        "badge": "CHAPTER 3 • SOFTWARE",
        "bullets": [
            "•  Operating System: Windows 10/11, macOS, or Ubuntu Linux 20.04+ (Cross-Platform).",
            "•  Web Browser: Google Chrome, Mozilla Firefox, Microsoft Edge, or Apple Safari.",
            "•  Container Runtime: Docker Desktop 24+ and Docker Compose v2+.",
            "•  Optional Local Tools: Python 3.12, Node.js 20 LTS, and Git."
        ]
    },
    # 27. Functional User
    {
        "title": "Functional Requirements: Player",
        "badge": "CHAPTER 3 • FUNCTIONAL REQUIREMENTS",
        "bullets": [
            "•  Register for athlete account, upload profile picture, and view personal biometric data.",
            "•  Inspect live match scoreboards, ball-by-ball commentary, and tournament standings.",
            "•  Review round-figure attendance records, match participation logs and drill scores.",
            "•  Request facility practice slots and download verified merit e-certificates with QR codes."
        ]
    },
    # 28. Functional Coach & Admin
    {
        "title": "Functional Requirements: Coach & Admin",
        "badge": "CHAPTER 3 • FUNCTIONAL REQUIREMENTS",
        "bullets": [
            "•  Coach: Live match scorepad (runs, wickets, overs, goals) & round-figure field attendance.",
            "•  Coach: Submit physical biometric test reports & assign tactical player roles in squads.",
            "•  Admin: Overall governance across sports catalog, tournament fixtures and facility slots.",
            "•  Admin: Maintain equipment inventory, approve ground bookings, and publish campus alerts."
        ]
    },
    # 29. Non-Functional
    {
        "title": "Non-Functional Requirements",
        "badge": "CHAPTER 3 • QUALITY REQUIREMENTS",
        "bullets": [
            "•  Usability: intuitive navigation tabs, high-contrast dark/light theme, and mobile responsiveness.",
            "•  Performance: sub-100ms API response times and fast Vite bundle loading under 1.5s.",
            "•  Security: JWT encryption, CSRF protection, salted password hashing, and role guardrails.",
            "•  Reliability & Portability: automated SQLite migrations and zero-downtime container restarts."
        ]
    },
    # 30. Feasibility
    {
        "title": "Feasibility Study",
        "badge": "CHAPTER 3 • FEASIBILITY",
        "bullets": [
            "•  Evaluates project viability across technical, economic, operational, schedule and legal aspects.",
            "•  Validates whether the complex portal meets college athletic governance standards.",
            "•  Ensures cost-effective development without reliance on expensive proprietary licensing.",
            "•  Confirms timely delivery within the collegiate BCA academic semester timeline."
        ]
    },
    # 31. Technical Feasibility
    {
        "title": "Technical Feasibility",
        "badge": "CHAPTER 3 • FEASIBILITY",
        "bullets": [
            "•  Built entirely on open-source, industry-standard technologies: React, Django, SQLite, Docker.",
            "•  Development tools (VS Code, Python, Node.js) are mature, reliable and extensively documented.",
            "•  Containerized architecture guarantees consistent operation across all developer hardware.",
            "•  The technical stack is fully feasible and future-proof for university athletics scaling."
        ]
    },
    # 32. Economic Feasibility
    {
        "title": "Economic Feasibility",
        "badge": "CHAPTER 3 • FEASIBILITY",
        "bullets": [
            "•  Zero software licensing cost: utilizes free open-source libraries and frameworks.",
            "•  Eliminates recurring expenditure on paper registers, printed vouchers and certificates.",
            "•  Minimal hardware footprint: runs smoothly on existing standard college lab equipment.",
            "•  Highly cost-effective solution delivering enterprise-grade athletic management for colleges."
        ]
    },
    # 33. Operational Feasibility
    {
        "title": "Operational Feasibility",
        "badge": "CHAPTER 3 • FEASIBILITY",
        "bullets": [
            "•  Designed with clean role-specific dashboards minimizing training overhead for users.",
            "•  Coaches, students and organizers can operate the platform on their smartphones via QR code.",
            "•  Admin review queues simplify complex operations into clear single-click approve/reject actions.",
            "•  Seamlessly integrates into existing college sports culture and annual athletic leagues."
        ]
    },
    # 34. Schedule and Legal
    {
        "title": "Schedule and Legal Feasibility",
        "badge": "CHAPTER 3 • FEASIBILITY",
        "bullets": [
            "•  Project completed systematically across academic milestones: Analysis, Design, Code, Docker.",
            "•  Strictly adheres to open-source MIT/BSD licensing standards for all third-party libraries.",
            "•  Ensures student data privacy with encrypted password vaults and protected health metrics.",
            "•  Fully compliant with university guidelines for collegiate final-year BCA project evaluations."
        ]
    },
    # 35. System Design Overview
    {
        "title": "System Design Overview",
        "badge": "CHAPTER 3 • SYSTEM DESIGN",
        "bullets": [
            "•  Translates software requirements into architectural, data and behavioral system models.",
            "•  System Flowchart captures global execution sequence and authentication routing.",
            "•  Data Flow Diagrams (DFD Level 0, 1, 2) illustrate data transformation pipelines.",
            "•  Entity-Relationship (ER) model and State Charts formalize persistence and lifecycles."
        ]
    },
    # 36. Flowchart (HAS IMAGE)
    {
        "title": "System Flowchart",
        "badge": "SYSTEM DESIGN • FLOWCHART",
        "image": "flowchart.png"
    },
    # 37. Flowchart Explanation
    {
        "title": "Flowchart: Process Explanation",
        "badge": "SYSTEM DESIGN • FLOWCHART",
        "bullets": [
            "•  User initiates session by opening the web portal on desktop or smartphone.",
            "•  Authentication engine verifies JWT credentials and routes user to their role-specific dashboard.",
            "•  Athletes inspect match scoreboards, request ground slots, or download verified certificates.",
            "•  Coaches mark daily attendance in round figures and input ball-by-ball match scores.",
            "•  Admin reviews facility bookings, equipment requisitions, and publishes broadcast notices."
        ]
    },
    # 38. DFD Level 0 (HAS IMAGE)
    {
        "title": "DFD Level 0 – Context Diagram",
        "badge": "DATA FLOW DESIGN",
        "image": "dfd_level_0.png"
    },
    # 39. DFD Level 1 User (HAS IMAGE)
    {
        "title": "DFD Level 1 – Athlete & Coach Module",
        "badge": "DATA FLOW DESIGN",
        "image": "dfd_level_1_user.png"
    },
    # 40. DFD Level 1 Admin (HAS IMAGE)
    {
        "title": "DFD Level 1 – Admin & Organization Module",
        "badge": "DATA FLOW DESIGN",
        "image": "dfd_level_1_admin.png"
    },
    # 41. DFD Level 2 (HAS IMAGE)
    {
        "title": "DFD Level 2 – Process Decomposition",
        "badge": "DATA FLOW DESIGN",
        "image": "dfd_level_2.png"
    },
    # 42. DFD Level 2 Explanation
    {
        "title": "DFD Level 2: Sub-Process Breakdown",
        "badge": "DATA FLOW DESIGN",
        "bullets": [
            "•  Process 2.1: Calculates round-figure attendance based strictly on field match participation.",
            "•  Process 2.2: Compiles physical biometric test reports (stamina, speed, agility ratings).",
            "•  Process 2.3: Streams live scoreboard updates with ball-by-ball commentary and run-rate math.",
            "•  Process 2.4: Assigns athletes to club rosters and updates team roles (bowler, keeper, striker)."
        ]
    },
    # 43. ER Diagram (HAS IMAGE)
    {
        "title": "Entity Relationship (ER) Diagram",
        "badge": "DATABASE DESIGN",
        "image": "er_diagram.png"
    },
    # 44. DB Overview
    {
        "title": "Database Overview",
        "badge": "DATABASE DESIGN • RELATIONAL ARCHITECTURE",
        "bullets": [
            "•  Database Engine: Relational SQLite3 (db.sqlite3) with normalized tables in 3NF.",
            "•  Core Accounts: auth_user, api_userprofile, and RoleChoices (Admin, Coach, Player, Org).",
            "•  Sports Catalog: api_sport, api_team, api_playerdetail, and api_coachhistory.",
            "•  Competitions: api_tournament, api_match, and live ball-by-ball commentary stream.",
            "•  Facilities & Gear: api_facilitybooking, api_equipment, and api_equipmentissue.",
            "•  Verifications: api_certificate (UUID keys), api_attendance, and api_feedback."
        ]
    },
    # 45. Data Dictionary
    {
        "title": "Data Dictionary: Main Table Groups",
        "badge": "DATABASE DESIGN • DATA DICTIONARY",
        "bullets": [
            "•  User & Auth: id (PK), username, email, password_hash, role, phone, avatar_url, bio.",
            "•  Teams & Rosters: id (PK), name, sport_id (FK), coach_id (FK), org_id (FK), wins, losses.",
            "•  Matches: id (PK), tournament_id (FK), team_a_id, team_b_id, score_a, score_b, status.",
            "•  Facility Bookings: id (PK), user_id (FK), facility_name, date, time_slot, status.",
            "•  Certificates: id (PK), cert_code (UUID), player_id (FK), tournament_id (FK), issue_date."
        ]
    },
    # 46. State Chart (HAS IMAGE)
    {
        "title": "State Chart Diagram",
        "badge": "SYSTEM DESIGN • STATE CHART",
        "image": "state_chart_diagram.png"
    },
    # 47. Sequence Diagram User (HAS IMAGE)
    {
        "title": "Sequence Diagram: Athlete Operations",
        "badge": "SYSTEM DESIGN • SEQUENCE DIAGRAM",
        "image": "sequence_diagram.png"
    },
    # 48. Sequence Diagram Admin
    {
        "title": "Sequence Diagram: Administrative Governance",
        "badge": "SYSTEM DESIGN • SEQUENCE DIAGRAM",
        "bullets": [
            "•  1. Sports Officer logs into admin dashboard with verified credentials.",
            "•  2. System queries pending facility reservation requests from api_facilitybooking.",
            "•  3. Admin validates ground availability and clicks single-click 'Approve' action.",
            "•  4. Django updates booking state to 'APPROVED' and auto-issues a gate access pass.",
            "•  5. System sends a real-time notification alert to the requesting athlete's dashboard."
        ]
    },
    # 49. Use Case Diagram (HAS IMAGE)
    {
        "title": "Use Case Diagram",
        "badge": "SYSTEM DESIGN • USE CASE",
        "image": "use_case_diagram.png"
    },
    # 50. Event Table
    {
        "title": "Event Table",
        "badge": "SYSTEM DESIGN • EVENT TABLE",
        "bullets": [
            "•  Event 1: Athlete signs up -> Trigger: Register Form -> Action: Creates User & Profile -> Output: JWT Token.",
            "•  Event 2: Ground booking -> Trigger: Submit Request -> Action: Validates Slot Conflict -> Output: Pending Pass.",
            "•  Event 3: Match score update -> Trigger: Coach Scorepad -> Action: Writes Ball Record -> Output: Live Feed.",
            "•  Event 4: Certificate generation -> Trigger: Tournament End -> Action: Computes UUID & QR -> Output: Verified Pass."
        ]
    },
    # 51. Implementation Overview
    {
        "title": "Implementation Overview",
        "badge": "CHAPTER 5 • IMPLEMENTATION",
        "bullets": [
            "•  Translates system designs into high-performance web components and secure API endpoints.",
            "•  Frontend built using modular React 19 architecture with instant state reactivity.",
            "•  Backend powered by Django REST Framework with SimpleJWT bearer token security.",
            "•  The following slides showcase actual working screens and features of the live platform."
        ]
    },
    # 52. Homepage (HAS IMAGE)
    {
        "title": "Homepage & Operations Portal",
        "badge": "IMPLEMENTATION • WEBSITE SCREEN",
        "image": "fig_dashboard.png",
        "caption": "The main portal introduces the complex, highlights active metrics and live matches."
    },
    # 53. Homepage Features
    {
        "title": "Homepage Interface Highlights",
        "badge": "IMPLEMENTATION • WEBSITE SCREEN",
        "bullets": [
            "•  High-impact hero section showcasing real-time athletics metrics and facility availability.",
            "•  Instant status indicator for matches currently LIVE in the collegiate sports complex.",
            "•  Quick-access navigation cards for Athletes, Teams, Tournaments, Grounds and Gear.",
            "•  Dynamic search directory enabling instant lookup of any player, coach or organization."
        ]
    },
    # 54. Multi-Role Registration (HAS IMAGE)
    {
        "title": "Multi-Role Registration & Login",
        "badge": "IMPLEMENTATION • USER ACCESS",
        "image": "fig_login_roles.png"
    },
    # 55. Auth & Roles
    {
        "title": "Authentication & Role Guardrails",
        "badge": "IMPLEMENTATION • USER ACCESS",
        "bullets": [
            "•  Public self-registration supports Athlete, Coach (with specialization) and Organization roles.",
            "•  Admin self-registration is strictly rejected (HTTP 400) to protect institutional governance.",
            "•  Secure credential authentication with PBKDF2 hashing protects all registered user accounts.",
            "•  JWT token rotation securely guards all backend API endpoints against unauthorized access."
        ]
    },
    # 56. Scoreboard (HAS IMAGE)
    {
        "title": "Live Scoreboard & Ball-by-Ball Match Engine",
        "badge": "IMPLEMENTATION • CORE FUNCTIONALITY",
        "image": "fig_scoreboard.png"
    },
    # 57. Teams & Squad (HAS IMAGE)
    {
        "title": "Teams View & Squad Management",
        "badge": "IMPLEMENTATION • CORE FUNCTIONALITY",
        "image": "fig_teams_squad.png"
    },
    # 58. Coaches (HAS IMAGE)
    {
        "title": "Coach Management & Team Appointment",
        "badge": "IMPLEMENTATION • CORE FUNCTIONALITY",
        "image": "fig_coaches.png"
    },
    # 59. Attendance (HAS IMAGE)
    {
        "title": "Round-Figure Match Attendance & Drills",
        "badge": "IMPLEMENTATION • CORE FUNCTIONALITY",
        "image": "fig_attendance.png"
    },
    # 60. Facilities (HAS IMAGE)
    {
        "title": "Sports Facilities & Ground Reservations",
        "badge": "IMPLEMENTATION • CORE FUNCTIONALITY",
        "image": "fig_facilities.png"
    },
    # 61. Equipment (HAS IMAGE)
    {
        "title": "Equipment Inventory & Gear Issuance",
        "badge": "IMPLEMENTATION • CORE FUNCTIONALITY",
        "image": "fig_equipment.png"
    },
    # 62. Certificates (HAS IMAGE)
    {
        "title": "Digital Certificates & QR Passports",
        "badge": "IMPLEMENTATION • CORE FUNCTIONALITY",
        "image": "fig_certificate.png"
    },
    # 63. Candidate Details
    {
        "title": "Candidate Detail Page & Athlete Biometrics",
        "badge": "IMPLEMENTATION • CORE FUNCTIONALITY",
        "bullets": [
            "•  Comprehensive 360-degree athletic profile displaying jersey number, position and team.",
            "•  Physical conditioning metrics: height, weight, BMI score, blood group and fitness rating.",
            "•  Historical career performance: matches played, total runs/goals, wickets/assists and win rate.",
            "•  Verified achievements, collegiate honors, and direct coach tactical feedback notes."
        ]
    },
    # 64. Inquiries & Alerts
    {
        "title": "Inquiries, Grievance Resolution & Alerts",
        "badge": "IMPLEMENTATION • USER MODULE",
        "bullets": [
            "•  Direct inquiry messaging system connecting student athletes with coaches and administrators.",
            "•  Category tagging for tournament appeals, gear replacement, and medical exemptions.",
            "•  Automated notification center alerting athletes upon booking approvals and schedule shifts.",
            "•  Administrative resolution tracking ensuring zero unresolved grievances across the complex."
        ]
    },
    # 65. Mobile Responsive UI (HAS IMAGE)
    {
        "title": "Mobile Responsive UI & QR Scanner",
        "badge": "IMPLEMENTATION • MOBILE ACCESS",
        "image": "fig_mobile_responsive.png"
    },
    # 66. Docker Architecture (HAS IMAGE)
    {
        "title": "Docker Multi-Container Architecture",
        "badge": "IMPLEMENTATION • DEPLOYMENT",
        "image": "fig_docker_arch.png"
    },
    # 67. User Experience
    {
        "title": "User Experience & Role Customization",
        "badge": "IMPLEMENTATION • USER MODULE",
        "bullets": [
            "•  Personalized dashboard tailored dynamically based on the authenticated user's assigned role.",
            "•  Athletes see upcoming match fixtures, verified attendance sheets, and issued sports gear.",
            "•  Coaches receive match day scorepads, roster selection tools, and physical drill reports.",
            "•  Organizations access club charters, coach appointment matrices, and private turf bookings."
        ]
    },
    # 68. Admin Control Center
    {
        "title": "Administrative Control Center",
        "badge": "IMPLEMENTATION • ADMIN MODULE",
        "bullets": [
            "•  Centralized high-level KPI metrics: total registered athletes, active teams, and revenue.",
            "•  Single-click approval workflow for ground bookings and equipment check-out requests.",
            "•  Tournament bracket generator managing multi-sport fixtures and venue allocations.",
            "•  Full database audit logging maintaining accountability across all facility transactions."
        ]
    },
    # 69. Admin Matrix
    {
        "title": "Administrative Operations Matrix",
        "badge": "IMPLEMENTATION • ADMIN MODULE",
        "bullets": [
            "•  Team Management: Charter clubs, reassign coaches, and approve inter-team transfers.",
            "•  Inventory Governance: Monitor equipment depreciation, retire worn gear, and order stock.",
            "•  Noticeboard Broadcasting: Broadcast urgent weather alerts and ground closure notices.",
            "•  Security Auditing: Inspect failed login attempts, revoke tokens, and manage admin privileges."
        ]
    },
    # 70. Testing (HAS IMAGE)
    {
        "title": "Software Testing & QA Execution Matrix",
        "badge": "CHAPTER 6 • TESTING",
        "image": "fig_testing_report.png",
        "caption": "Comprehensive verification across 20 test cases, automated Django suite, and cross-platform tests."
    },
    # 71. Conclusion
    {
        "title": "Conclusion",
        "badge": "CHAPTER 7 • CONCLUSION",
        "bullets": [
            "•  The Sports Complex Management System successfully digitizes collegiate athletics operations.",
            "•  Replaces inefficient paper-based logs with real-time scoring, scheduling and inventory control.",
            "•  Role-Based Access Control and JWT authentication protect sensitive student records.",
            "•  Docker containerization makes the entire solution 100% portable for any host machine."
        ]
    },
    # 72. Future Scope
    {
        "title": "Future Scope",
        "badge": "CHAPTER 7 • FUTURE SCOPE",
        "bullets": [
            "•  AI Predictive Analytics: Machine learning models to forecast athlete fatigue and injury risk.",
            "•  IoT Turnstile Integration: Automated biometric RFID gate access synced with valid booking passes.",
            "•  Payment Gateway Integration: UPI and Razorpay support for external public ground rentals.",
            "•  Video Highlights Integration: Automated highlight generation from live match camera streams."
        ]
    },
    # 73. References
    {
        "title": "References",
        "badge": "CHAPTER 7 • REFERENCES",
        "bullets": [
            "•  React 19 Official Documentation (https://react.dev).",
            "•  Django 5 & Django REST Framework Documentation (https://www.django-rest-framework.org).",
            "•  Docker & Docker Compose Guides (https://docs.docker.com).",
            "•  Project Report: Sports Complex Management System, Lokmanya BBA BCA College.",
            "•  Thank you! Questions and feedback are welcome."
        ]
    }
]

def update_presentation():
    print(f"[*] Loading template: {TEMPLATE_PATH}")
    prs = pptx.Presentation(TEMPLATE_PATH)
    total_slides = len(prs.slides)
    print(f"[*] Total slides in template: {total_slides}")

    # ==========================================
    # SLIDE 1: Title Slide
    # ==========================================
    slide1 = list(prs.slides)[0]
    for s in slide1.shapes:
        if s.has_text_frame:
            for p in s.text_frame.paragraphs:
                txt = p.text.strip()
                if "FlyFusion" in txt:
                    p.text = "Sports Complex"
                elif "TOUSISM" in txt or "TOURISM" in txt:
                    p.text = "ATHLETIC OPERATIONS & SPORTS FACILITY PORTAL"
                elif "BCA SEM-5" in txt:
                    p.text = "BCA SEM-5  |  Sports Complex Management System"

    # ==========================================
    # SLIDES 2 to 73: Update Content & Replace Images
    # ==========================================
    for idx in range(1, total_slides):
        slide = list(prs.slides)[idx]
        slide_num = idx + 1
        data = SLIDES_DATA[idx] if idx < len(SLIDES_DATA) else {}
        if not data:
            continue

        # Update Footer & Slide Number on every slide
        for s in slide.shapes:
            if s.has_text_frame:
                for p in s.text_frame.paragraphs:
                    txt = p.text.strip()
                    if "BCA SEM-5" in txt or "FlyFusion" in txt:
                        p.text = "BCA SEM-5  |  Sports Complex Management System"
                    elif txt.isdigit() and int(txt) == slide_num:
                        p.text = str(slide_num)

        # 1. Update Title & Category Badge
        # Shape: TextBox 4 is Title, TextBox 5 is Badge
        title_shape = None
        badge_shape = None
        for s in slide.shapes:
            if s.name == "TextBox 4":
                title_shape = s
            elif s.name == "TextBox 5":
                badge_shape = s

        if title_shape and title_shape.has_text_frame and "title" in data:
            p = title_shape.text_frame.paragraphs[0]
            p.text = data["title"]
            p.font.name = "Aptos Display"
            p.font.bold = True

        if badge_shape and badge_shape.has_text_frame and "badge" in data:
            p = badge_shape.text_frame.paragraphs[0]
            p.text = data["badge"]
            p.font.name = "Aptos"
            p.font.bold = True

        # 2. If slide has split comparison columns (Slide 10, 14)
        if "col1_bullets" in data and "col2_bullets" in data:
            # Update columns
            col1_header = None; col1_body = None; col2_header = None; col2_body = None
            for s in slide.shapes:
                if s.name == "TextBox 9": col1_header = s
                elif s.name == "TextBox 10": col1_body = s
                elif s.name == "TextBox 12": col2_header = s
                elif s.name == "TextBox 13": col2_body = s

            if col1_header and col1_header.has_text_frame:
                col1_header.text_frame.paragraphs[0].text = data.get("col1_title", "")
            if col2_header and col2_header.has_text_frame:
                col2_header.text_frame.paragraphs[0].text = data.get("col2_title", "")

            if col1_body and col1_body.has_text_frame:
                tf = col1_body.text_frame
                tf.clear()
                for i, b in enumerate(data["col1_bullets"]):
                    p = tf.add_paragraph() if i > 0 else tf.paragraphs[0]
                    p.text = b
                    p.font.size = Pt(14)
                    p.space_after = Pt(10)

            if col2_body and col2_body.has_text_frame:
                tf = col2_body.text_frame
                tf.clear()
                for i, b in enumerate(data["col2_bullets"]):
                    p = tf.add_paragraph() if i > 0 else tf.paragraphs[0]
                    p.text = b
                    p.font.size = Pt(14)
                    p.space_after = Pt(10)

        # 3. Standard Bullet Slides
        elif "bullets" in data:
            body_shape = None
            for s in slide.shapes:
                if s.name == "TextBox 8":
                    body_shape = s
                    break
            if body_shape and body_shape.has_text_frame:
                tf = body_shape.text_frame
                tf.clear()
                for i, b in enumerate(data["bullets"]):
                    p = tf.add_paragraph() if i > 0 else tf.paragraphs[0]
                    p.text = b
                    p.font.name = "Aptos"
                    p.font.size = Pt(17)
                    p.space_after = Pt(14)

        # 4. Image Slides
        if "image" in data:
            img_file = os.path.join(DIAGRAMS_DIR, data["image"])
            if os.path.exists(img_file):
                # Find existing picture shape
                pic_shape = None
                for s in slide.shapes:
                    if s.shape_type == MSO_SHAPE_TYPE.PICTURE:
                        pic_shape = s
                        break

                if pic_shape:
                    left = pic_shape.left
                    top = pic_shape.top
                    width = pic_shape.width
                    height = pic_shape.height
                    # Remove old shape
                    sp = pic_shape._element
                    sp.getparent().remove(sp)
                    # Add new picture with exact position & bounds
                    slide.shapes.add_picture(img_file, left, top, width, height)
                else:
                    # Place standard centered image
                    slide.shapes.add_picture(img_file, Inches(1.2), Inches(1.4), Inches(10.8), Inches(5.1))

        # Update figure caption if present
        if "caption" in data:
            for s in slide.shapes:
                if s.name == "TextBox 10" and s.has_text_frame:
                    s.text_frame.paragraphs[0].text = data["caption"]

        print(f"[OK] Processed Slide {slide_num}: {data.get('title', 'N/A')}")

    print(f"[*] Saving presentation to: {OUTPUT_PPTX}")
    prs.save(OUTPUT_PPTX)
    print(f"[OK] PPTX saved successfully ({os.path.getsize(OUTPUT_PPTX):,} bytes)")

def convert_pptx_to_pdf():
    print(f"[*] Converting PPTX to PDF via PowerPoint COM API...")
    try:
        ppt_app = win32com.client.Dispatch("PowerPoint.Application")
        # Open presentation
        presentation = ppt_app.Presentations.Open(OUTPUT_PPTX, WithWindow=False)
        # ppSaveAsPDF = 32
        presentation.SaveAs(OUTPUT_PDF, 32)
        presentation.Close()
        ppt_app.Quit()
        print(f"[OK] PDF created successfully at: {OUTPUT_PDF} ({os.path.getsize(OUTPUT_PDF):,} bytes)")
    except Exception as e:
        print(f"[!] Warning: PowerPoint conversion error: {e}")

if __name__ == "__main__":
    update_presentation()
    convert_pptx_to_pdf()
