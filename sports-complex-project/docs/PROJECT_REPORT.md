# Sports Complex Management System — Comprehensive Project Report & Technical Architecture

**Course:** Bachelor of Computer Applications (BCA) — Semester 5  
**University Guidelines:** Gujarat Technological University (GTU)  
**Project Title:** Sports Complex Management System (SCMS)  
**Submitted By:**
1. **Prajapati Rahul** — Enrollment No: `243180601080`
2. **Shankhala Sahil** — Enrollment No: `243180601095`

**Academic Year:** 2025 – 2026

---

## Deliverables & Documentation Index
- 📄 **Official Project Report Document:** [`PROJECT_REPORT.md`](./PROJECT_REPORT.md) *(Master Documentation & Technical Architecture)*
- 📝 **Official Word Report Document:** [`Sports_Complex_Management_Project_Report.docx`](./Sports_Complex_Management_Project_Report.docx) *(Examiner Ready Document)*
- 📘 **Dedicated 5W Architecture Theory Guide:** [`Sports_Complex_5W_Architecture_Theory.pdf`](./Sports_Complex_5W_Architecture_Theory.pdf) *(Examiner Viva Guide)*
- 🎨 **System Architecture Diagrams:** [`docs/diagrams/`](./docs/diagrams/)
- 🧪 **Automated Test Suite (43 Tests):** `python manage.py test api` *(Ran 43 tests in 244.930s, 100% OK)*

---

## Table of Contents
1. [Chapter 1: Project Overview & Objectives](#chapter-1-project-overview--objectives)
2. [Chapter 2: In-Depth Technology Stack & Specification](#chapter-2-in-depth-technology-stack--specification)
   - 2.1 Frontend Engineering Technologies
   - 2.2 Backend Engineering Technologies
   - 2.3 Database Management Engine
   - 2.4 Mobile PWA & Hybrid App Architecture
   - 2.5 Development, Debugging & Bundling Toolchain
3. [Chapter 3: Requirement Analysis & Architectural Diagrams](#chapter-3-requirement-analysis--architectural-diagrams)
4. [Chapter 4: Relational Data Dictionary (16 Models)](#chapter-4-relational-data-dictionary-16-models)
5. [Chapter 5: Implementation, Network & Navigation Architecture](#chapter-5-implementation-network--navigation-architecture)
   - 5.1 System Architecture & Layered Setup
   - 5.2 Screen Implementations & Visual Components
   - 5.3 Backend REST APIs & ViewSets
   - 5.4 Breakdown of Core Functional Modules
   - 5.5 Engineering of Dark / Light Theme Engine
   - 5.6 Mobile App PWA & Responsive Local-Network QR Engine
   - 5.7 Network System & Communication Pipeline (Client-Server, CORS, REST, Polling)
   - 5.8 Page-to-Page Interconnection & State Routing System (Navigation Architecture)
   - 5.9 Complete Backend Architecture & Confidentiality Engine (Role Data Isolation)
   - 5.10 Complete Frontend System & Component Hierarchy
   - 5.11 Dynamic Sports-Specific Data Formatting Engine
6. [Chapter 6: Comprehensive Test Matrix & Automated QA Verification](#chapter-6-comprehensive-test-matrix--automated-qa-verification)
7. [Chapter 7: Examiner Viva Guide & Universal Demo Logins](#chapter-7-examiner-viva-guide--universal-demo-logins)
8. [Chapter 8: Conclusion & Future Scope](#chapter-8-conclusion--future-scope)

---

## Chapter 1: Project Overview & Objectives

### 1.1 Problem Statement
In traditional collegiate sports administration, athlete management, facility scheduling, equipment inventory, and tournament brackets are handled via disjointed paper registers, spreadsheets, or physical notice boards. This results in:
- Double-booking of stadiums and courts.
- Lack of live match updates for students and alumni.
- Lost or unaccounted sports gear with zero audit logs.
- Unverifiable participation and merit certificates prone to forgery.
- Data leaks where confidential administrative feedback is visible across different user roles.

### 1.2 Proposed Solution: Sports Complex Management System (SCMS)
SCMS is a decoupled, modern enterprise web and mobile platform engineered to automate and digitize all aspects of college athletic administration. It provides a Single Page Application (SPA) frontend built on React 19 and Vite, a secure RESTful API backend powered by Django 6.1 and Django REST Framework, an ACID-compliant SQLite 3 relational database, and real-time polling synchronization.

---

## Chapter 2: In-Depth Technology Stack & Specification

### 2.1 Frontend Engineering Technologies
| Technology | Version / Spec | Semantic Purpose in Project |
| :--- | :--- | :--- |
| **React** | `v19.0.0` | Component-based Single Page Application (SPA). Employs modern Functional Components, Hooks (`useState`, `useEffect`, `useMemo`, `useCallback`) for declarative UI state management without page reloads. |
| **Vite** | `v8.3.5` | Next-generation frontend tooling offering lightning-fast Hot Module Replacement (HMR < 50ms) via native ES Modules (ESM) and an optimized Rolldown production bundler. |
| **CSS3 Custom Properties** | Native W3C Standard | Decoupled dynamic theme engine. Variables (`--bg-page`, `--bg-card`, `--accent-primary`, `--border-color`) switch between Light and Dark mode with 0.25s cinematic cubic-bezier transitions with zero DOM reflow. |
| **Lucide React** | `v1.16.0` | High-performance, tree-shaken SVG icon library providing clean, accessible iconography for sports facilities, scoreboards, and navigation bars. |
| **Canvas-Confetti** | `v1.9.4` | Physics-based micro-interaction particle engine triggering celebration animations on match boundaries, sixes, goals, and certificate downloads. |
| **Axios & Fetch Client** | Modern Web API | Asynchronous promise-based HTTP client handling RESTful communication, JSON request serialization, and error response interceptors. |

### 2.2 Backend Engineering Technologies
| Technology | Version / Spec | Semantic Purpose in Project |
| :--- | :--- | :--- |
| **Python** | `v3.14.7` | High-level, type-safe, object-oriented runtime environment powering all backend business logic, cryptographic signing, and reporting scripts. |
| **Django Framework** | `v6.1.2` | High-level Python web framework providing architectural security (CSRF defense, SQL injection protection via parameterization, XSS mitigation) and a powerful Object-Relational Mapper (ORM). |
| **Django REST Framework (DRF)** | `v3.18.0` | Toolkit for constructing Web APIs. Implements `ModelViewSet`, `ModelSerializer`, nested relational serializers, and `@action` endpoints. |
| **SimpleJWT** | `v5.5.0` | Stateless JSON Web Token authentication providing cryptographic token generation (`access_token` and `refresh_token`) for role-based sessions. |
| **django-cors-headers** | `v4.9.0` | Cross-Origin Resource Sharing middleware enabling secure cross-origin requests between the Vite development server (`http://localhost:5173`) and Django (`http://localhost:8000`). |

### 2.3 Database Management Engine
- **Engine:** SQLite 3 (Production-ready relational schema, ACID-compliant transactions).
- **Relational Tables:** 16 interlinked database models enforcing Foreign Key constraints, cascade behaviors, and index optimizations.
- **Migration Engine:** Django Database Migrations managing schema versions (`0001_initial.py` through `0004_notification_target_role.py`).

### 2.4 Mobile PWA & Hybrid App Architecture
- **Responsive Web PWA:** Mobile-first responsive flexbox layout with dynamic QR server integration (`api.qrserver.com`) allowing instant mobile testing over local Wi-Fi.
- **React Native (Expo SDK 58):** Standalone mobile client using native `View`, `Text`, `ScrollView`, and `AsyncStorage` for 60fps native performance.

---

## Chapter 3: Requirement Analysis & Architectural Diagrams

The system architecture is validated through official system design artifacts located in [`docs/diagrams/`](./docs/diagrams/):
1. **Flowchart Diagram:** [`docs/diagrams/flowchart.png`](./docs/diagrams/flowchart.png) — User journey from authentication through facility reservation and live score tracking.
2. **DFD Level 0 (Context Diagram):** [`docs/diagrams/dfd_level_0.png`](./docs/diagrams/dfd_level_0.png) — Top-level system interactions between Admin, Coach, Player, Organizer, and SCMS Core.
3. **DFD Level 1 Diagram:** [`docs/diagrams/dfd_level_1.png`](./docs/diagrams/dfd_level_1.png) — Subsystem data flow for live scores, inventory, and certificate verification.
4. **Entity-Relationship (ER) Schema:** [`docs/diagrams/er_diagram.png`](./docs/diagrams/er_diagram.png) — Relational mappings between 16 database entities.
5. **UML Use Case Diagram:** [`docs/diagrams/use_case_diagram.png`](./docs/diagrams/use_case_diagram.png) — 4-tier actor authorization boundaries.

---

## Chapter 4: Relational Data Dictionary (16 Models)

The SCMS backend implements 16 relational models in `backend/api/models.py`:
1. **`auth_user`**: Core authentication record (Username, email, hashed password, is_staff, is_superuser flag).
2. **`UserProfile`**: 1-to-1 extension with phone, avatar_url, bio, emergency contact, and role (`RoleChoices`: `ADMIN`, `ORGANIZER`, `COACH`, `PLAYER`).
3. **`Sport`**: Sport categories (Cricket, Football, Badminton, Basketball, Volleyball, Tennis, Athletics) with rules, icon, and description.
4. **`Team`**: Squad rosters, sport category, coach assignment (`User`), captain assignment (`User`), logo, and standings (wins, losses, draws).
5. **`PlayerDetail`**: Athlete biometrics (height, weight, blood group), jersey number, and career statistics (runs, wickets, goals, points, matches_played).
6. **`Tournament`**: Multi-sport championships, organizer user, prize pools, venue, start/end dates, knockout brackets, and active status.
7. **`Match`**: Competing teams, sport, match date, venue, status (`SCHEDULED`, `LIVE`, `COMPLETED`), scores, and ball-by-ball commentary JSON array.
8. **`Attendance`**: Unified match-based round-figure attendance (`matches_scheduled`, `matches_played`, `drills_attended`, `practice_matches`, `selection_status`, `coach`, `player`, `date`, `session_type`, `remarks`).
9. **`FacilityBooking`**: Ground and court slots reserved exclusively by Organizers (`facility_name`, `booked_by`, `booking_date`, `start_time`, `end_time`, `event_name`, `requires_floodlights`, `status`).
10. **`Equipment`**: Central inventory assets (`name`, `sport`, `total_quantity`, `available_quantity`, `condition`, `storage_location`).
11. **`EquipmentIssue`**: 4-stage lifecycle request (`equipment`, `requested_by`, `organization`, `quantity`, `status` [`PENDING_ORG`, `PENDING_ADMIN`, `APPROVED`, `REJECTED`, `RETURNED`], `expected_return`, `returned_date`, `remarks`, `admin_remarks`).
12. **`Certificate`**: Verifiable credentials with unique alphanumeric codes (`code`, `athlete_name`, `sport`, `achievement_title`, `issue_date`, `verified`).
13. **`Notification`**: Broadcast and targeted notifications with `target_role` (`ALL`, `ADMIN`, `ORGANIZER`, `COACH`, `PLAYER`).
14. **`Feedback`**: Hierarchical support inquiries with sender/target role mapping (`user`, `sender_role`, `target_role`, `category`, `subject`, `message`, `status`, `admin_reply`).
15. **`Organization`**: Accredited sports department/body (`name`, `coordinator_name`, `coordinator`, `email`, `phone`, `city`, `sport`, `selected_coach`, `active_tournaments_count`).
16. **`CoachHistory`**: Coach career metrics and verified reviews (`coach`, `teams_led_count`, `winners_count`, `win_percentage`, `experience_years`, `specialization`, `reviews_data` JSON list).
17. **`PlayerTestReport`**: Physical conditioning metrics (`player`, `coach`, `fitness_index`, `sprint_100m_sec`, `yoyo_stamina_level`, `agility_score`, `technical_rating`, `test_date`, `coach_remarks`).

---

## Chapter 5: Implementation, Network & Navigation Architecture

### 5.7 Network System & Communication Pipeline

The SCMS platform operates as a decoupled, distributed client-server network:

```
[ Mobile Browser / PWA ]       [ Desktop Browser (Vite SPA) ]
      (Port 5173 / LAN)                     (Port 5173)
             │                                   │
             └─────────────────┬─────────────────┘
                               │ HTTP / RESTful Requests (JSON)
                               │ Pre-flight OPTIONS & CORS Handshake
                               ▼
            ┌─────────────────────────────────────────┐
            │       Django REST Backend (Port 8000)   │
            │  ┌───────────────────────────────────┐  │
            │  │  django-cors-headers Middleware    │  │
            │  └─────────────────┬─────────────────┘  │
            │                    ▼                    │
            │  ┌───────────────────────────────────┐  │
            │  │  URL Router (api/urls.py)         │  │
            │  └─────────────────┬─────────────────┘  │
            │                    ▼                    │
            │  ┌───────────────────────────────────┐  │
            │  │  DRF ModelViewSets (api/views.py) │  │
            │  └─────────────────┬─────────────────┘  │
            │                    ▼                    │
            │  ┌───────────────────────────────────┐  │
            │  │  DRF Serializers & Validation     │  │
            │  └─────────────────┬─────────────────┘  │
            │                    ▼                    │
            │  ┌───────────────────────────────────┐  │
            │  │  Django ORM Engine (api/models.py)│  │
            │  └─────────────────┬─────────────────┘  │
            └────────────────────┼────────────────────┘
                                 ▼
                     ┌───────────────────────┐
                     │ SQLite 3 (db.sqlite3) │
                     └───────────────────────┘
```

#### 1. Client-Server Network Topology & Port Allocation
- **Frontend Server:** Runs on `http://127.0.0.1:5173` (development) or `http://<LAN-IP>:5173` (local network). It serves the compiled HTML, CSS, and bundled JavaScript assets.
- **Backend API Server:** Runs on `http://127.0.0.1:8000` (WSGI server). All client data queries target `http://127.0.0.1:8000/api/`.

#### 2. Cross-Origin Resource Sharing (CORS) Security Protocol
Because the frontend and backend run on distinct ports (5173 vs 8000), web browsers automatically enforce the Same-Origin Policy. SCMS incorporates `django-cors-headers`:
- Handles pre-flight `OPTIONS` requests sent by browsers before write operations (`POST`, `PUT`, `DELETE`).
- Injects whitelist response headers:
  * `Access-Control-Allow-Origin: *` (or specific client origin)
  * `Access-Control-Allow-Methods: GET, POST, PUT, PATCH, DELETE, OPTIONS`
  * `Access-Control-Allow-Headers: Authorization, Content-Type, Accept`

#### 3. Stateless RESTful HTTP Lifecycle
Every user transaction follows a standard stateless request-response sequence:
1. **Request:** Frontend triggers `axios.get('/api/matches/')` or `fetch(...)` with an optional `Authorization: Bearer <token>` header.
2. **Routing:** Django URL dispatcher matches `/api/matches/` to `MatchViewSet`.
3. **Execution & Isolation:** ViewSet invokes `get_queryset()`, applying role-based security filters.
4. **Serialization:** `MatchSerializer` converts database model instances into lightweight JSON arrays.
5. **Response:** Server returns an HTTP status code (`200 OK`, `201 Created`, `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`) with the JSON payload.

#### 4. Real-Time Polling Synchronization (Heartbeat Engine)
To provide real-time live match scores and instant notification stack updates without the infrastructure complexity or firewall drops associated with WebSockets:
- `frontend/src/App.jsx` establishes an automated 10-second heartbeat polling cycle via `setInterval`.
- Every 10 seconds, the frontend issues lightweight asynchronous `GET` requests to `/api/matches/` and `/api/notifications/`.
- If match scores or commentary change on the field, the scoreboard updates seamlessly across all open browser screens.

#### 5. Local Area Network (LAN) & Dynamic QR Code Delivery
- In `MobileAppSection.jsx`, the system inspects `window.location.hostname` at runtime.
- If running on a campus Wi-Fi network (e.g. `192.168.1.87`), it dynamically generates a QR code via `https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=http://192.168.1.87:5173`.
- Any smartphone scanning this QR code instantly connects to the application without manual typing.

---

### 5.8 Page-to-Page Interconnection & State Routing System (Navigation Architecture)

SCMS is built as a Single Page Application (SPA). Rather than forcing disruptive full-page browser reloads, navigation is driven by centralized React state orchestration:

```
                                  ┌────────────────────────┐
                                  │      Navbar.jsx        │
                                  │ (Search, Tabs, Roles)  │
                                  └───────────┬────────────┘
                                              │ Emits Tab Switch & Search Selection
                                              ▼
                                 ┌───────────────────────────┐
                                 │         App.jsx           │
                                 │ State: activeTab          │
                                 │ State: selectedCandidate  │
                                 │ State: previousTab        │
                                 │ State: user & role        │
                                 └─────────────┬─────────────┘
                                               │
       ┌───────────────┬───────────────────────┼────────────────────────┬────────────────┐
       ▼               ▼                       ▼                        ▼                ▼
┌──────────────┐┌──────────────┐    ┌────────────────────┐    ┌─────────────────┐┌──────────────┐
│DashboardView ││ScoreboardView│    │CandidateDetailPage │    │   FeedbackView  ││  TeamsView   │
│              ││              │    │ (Dedicated Dossier)│    │(Inquiry System) ││(Add Team Org)│
└──────┬───────┘└──────────────┘    └──────────┬─────────┘    └─────────────────┘└──────────────┘
       │                                       │
       │ "View Live Scoreboard" -> 'scores'    │ "← Back to Dashboard" -> previousTab
       │ "Player Profiles"      -> 'players'   │ "Send Inquiry"        -> 'feedback'
       │                                       │ "Attendance Sheet"    -> 'attendance'
```

#### 1. Master Tab Orchestration (`App.jsx`)
- Master state variables:
  ```jsx
  const [activeTab, setActiveTab] = useState('dashboard');
  const [selectedCandidate, setSelectedCandidate] = useState(null);
  const [previousTab, setPreviousTab] = useState('dashboard');
  ```
- Rendering engine uses declarative conditional switching:
  - If `activeTab === 'dashboard'`, renders `<DashboardView />`.
  - If `activeTab === 'scores'`, renders `<ScoreboardView />`.
  - If `activeTab === 'candidate-detail'`, renders `<CandidateDetailPage />`.
  - If `activeTab === 'feedback'`, renders `<FeedbackView />`.
  - If `activeTab === 'teams'`, renders `<TeamsView />`.

#### 2. Search Popover to Dedicated Full-Page Candidate Dossier Connection
1. The user types a name or sport into the search bar in `Navbar.jsx`.
2. Asynchronous querying filters the player/coach directory in real-time.
3. When the user clicks any search result, `Navbar.jsx` invokes `onSelectCandidate(candidate)`.
4. `App.jsx` handles this callback:
   ```jsx
   const handleSelectCandidate = (candidate) => {
     setSelectedCandidate(candidate);
     setPreviousTab(activeTab); // Stores previous view for safe back-navigation
     setActiveTab('candidate-detail'); // Switches view to full-page dossier
   };
   ```
5. `CandidateDetailPage.jsx` renders a full-page dossier featuring career metrics, biometrics, physical test bars, and verified certificates.

#### 3. Breadcrumb & History Preservation (`← Back to Dashboard`)
- Inside `CandidateDetailPage.jsx`, clicking `← Back to Dashboard` triggers `onBack()`:
  ```jsx
  const handleBack = () => {
    setActiveTab(previousTab || 'dashboard');
    setSelectedCandidate(null);
  };
  ```
- This returns the user immediately to the view they were previously inspecting without losing scroll position or tab state.

#### 4. Cross-View Navigation Shortcuts
- **Dashboard View:**
  - "View Live Scoreboard" button calls `setActiveTab('scores')`.
  - "Player Profiles" button calls `setActiveTab('players')`.
  - Key Metric Cards (Athletes, Matches, Tournaments, Teams, Equipment, Grounds) click directly to their respective views.
- **Candidate Detail Page:**
  - "Send Inquiry" button triggers `setActiveTab('feedback')` with candidate context.
  - "Attendance Sheet" button triggers `setActiveTab('attendance')`.
- **Inquiries / Support View:**
  - Submitting an inquiry automatically dispatches a notification to the responsible authority and invokes `onRefresh()`, synchronizing the notification badge across the application.

---

### 5.9 Complete Backend Architecture & Confidentiality Engine (Role Data Isolation)

#### 1. Layered MVC/MVT Request Processing Flow
```
Incoming HTTP Request
       │
       ▼
[ Django Middlewares ] ──── (Authentication, Security, CORS)
       │
       ▼
[ api/urls.py (DefaultRouter) ] ──── (Dispatches URL pattern to ViewSet)
       │
       ▼
[ api/views.py (ModelViewSet) ] ──── (Applies get_queryset role security)
       │
       ▼
[ api/serializers.py ] ──── (Validates incoming data & formats JSON output)
       │
       ▼
[ api/models.py (Django ORM) ] ──── (Executes parameterized SQL queries)
       │
       ▼
[ SQLite 3 Database ] ──── (Reads/Writes tables with ACID guarantees)
```

#### 2. Four-Role Permission Matrix & Access Control (RBAC)

The system implements strict server-side role validation across all API endpoints:

| Action / Capability | 👑 ADMIN (Sports Director) | 🏢 ORGANIZER ("Organization") | 📋 COACH (Tactical Lead) | ⚡ PLAYER (Athlete) |
| :--- | :---: | :---: | :---: | :---: |
| **Organization Management** | Full CRUD (`/api/organizations/`) | Read-Only | Read-Only | Read-Only |
| **Coach Appointment** | View | **Appoint / Unassign** (`assign_coach`) | Read-Only | No Access |
| **Ground Reservation** | Update Status | **Exclusive Booking** (`POST /api/bookings/`) | Forbidden (403) | Forbidden (403) |
| **Equipment Inventory Control** | Add / Edit / Restock | Read-Only | Read-Only | Read-Only |
| **Equipment Request Lifecycle** | **Final Approval / Return** | **Review & Forward to Admin** | **Submit Requirement** | No Access |
| **Attendance Sheet Logging** | Full Access | Read-Only | **Record Round-Figure Counts** | Personal Read-Only |
| **Physical Test Reports** | Full Access | Read-Only | **Record Conditioning Scores** | Personal Read-Only |
| **Live Match Scoring** | Allowed | Allowed | **Primary Scorer** | Read-Only |
| **Search Directory** | Global Search | Global Search | Global Search | Global Search |
| **Inquiry / Feedback Target** | Receives Org Inquiries | Receives Coach/Player Inquiries | Receives Player Inquiries | Submits Inquiries |
| **Public Registration** | Blocked | Blocked | Blocked | **Allowed (`PLAYER` only)** |

#### 3. Equipment Request 4-Stage Lifecycle Engine
1. **Stage 1 (Coach Submission):** The authenticated coach creates a request via `POST /api/equipment-issues/` specifying sport, equipment, quantity, expected return date, and remarks. The backend automatically binds `requested_by = request.user`, attaches the coach's appointed organization, and sets status to `PENDING_ORG`.
2. **Stage 2 (Organization Review):** The organization inspects requirements submitted by their assigned coaches. The organization can **Forward to Admin** (`PENDING_ADMIN`) or reject the request.
3. **Stage 3 (Admin Final Approval):** Administrators review forwarded requests. If `available_quantity < requested_quantity` or the equipment is unavailable, approval is denied. Upon approval, available stock decrements atomically by the requested quantity and status becomes `APPROVED`.
4. **Stage 4 (Return & Restocking):** When equipment is returned, status is set to `RETURNED`, capturing `returned_date` and atomically restoring available stock. State machine guards prevent double-deduction or duplicate restocking.

#### 4. Round-Figure Match Attendance Calculation
- **Integer Match Attendance:** If 5 matches are scheduled in a tournament and an athlete plays in 3, the attendance record stores `matches_scheduled = 5` and `matches_played = 3` (as an exact integer), rather than an ambiguous fractional or boolean day-present indicator.
- **Multi-Category Tracking:** In addition to match count, the sheet stores `drills_attended` (integer count), `practice_matches` (integer count), and `selection_status` (`SELECTED`, `RESERVE`, `RESTED`, `BENCHED`).
- **Server-Side Bounds:** Validates $0 \le \text{matches\_played} \le \text{matches\_scheduled}$ and non-negative counts. Modifying attendance is strictly restricted to `COACH` and `ADMIN`.

#### 5. Exclusive Ground Booking Workflow
- **Role Lock:** Ground booking creation (`POST /api/bookings/`) is strictly restricted to `ORGANIZER`. Any booking call by Coaches or Players is rejected with HTTP 403 Forbidden.
- **Double-Booking Prevention:** Checks existing confirmed bookings for court, date, and overlapping time slots to block scheduling conflicts.

#### 6. Live Search & Candidate Dossier
- **Dynamic Search Endpoint:** `GET /api/search/?q=...` searches across `PlayerDetail`, `CoachHistory`, and `Organization` database records.
- **Candidate Dossier:** Navigating from search opens `CandidateDetailPage.jsx` displaying genuine biometrics, physical test bars, verified credentials, and coach history (teams led, win %, specialization, reviews) without hard-coded fallbacks.

#### 7. Organization & Coach Assignment
- **Admin Org CRUD:** Administrators create and remove organizations (`/api/organizations/`).
- **Coach Appointment:** Organizers appoint coaches via `POST /api/organizations/{id}/assign_coach/`. The backend verifies that the appointed user possesses `role = 'COACH'`. The appointment persists across reloads and displays live coach history.

#### 8. Strict Role Confidentiality Engine
To prevent unauthorized access and data leaks (e.g. ensuring an Organizer cannot access confidential Admin grievances or Director-level system issues):
- **Feedback & Inquiry Isolation (`FeedbackViewSet.get_queryset`):**
  ```python
  def get_queryset(self):
      user = self.request.user
      role = getattr(user.profile, 'role', 'PLAYER') if hasattr(user, 'profile') else 'PLAYER'
      
      if role == 'ADMIN':
          # Admins have full clearance across all grievances
          return Feedback.objects.all().order_by('-created_at')
      
      # Organizers only receive inquiries targeted to ORGANIZER or sent by them
      # Admin private inquiries and grievances are strictly excluded
      filter_q = Q(target_role=role)
      if user.is_authenticated:
          filter_q |= Q(user=user)
      return Feedback.objects.filter(filter_q).order_by('-created_at')
  ```
- **Notification Privacy Isolation (`NotificationViewSet.get_queryset`):**
  ```python
  def get_queryset(self):
      user = self.request.user
      role = getattr(user.profile, 'role', 'PLAYER') if hasattr(user, 'profile') else 'PLAYER'
      
      if role == 'ADMIN':
          return Notification.objects.all().order_by('-created_at')
      
      # Users only receive broadcast notifications ('ALL') or those addressed to their exact role
      return Notification.objects.filter(
          Q(target_role='ALL') | Q(target_role=role)
      ).order_by('-created_at')
  ```

#### 9. Automated System Event Triggers (Signals via ORM Hooks)
- **New Team Registration:** Creating a team triggers an automated notification to coaches and administrators.
- **Ground Booking Request:** When a booking is submitted or approved, a notification is automatically dispatched to the applicant.
- **Equipment Stock Checkout:** Decrements inventory atomically and generates an equipment alert if stock falls below minimum thresholds.
- **Support Inquiry Reply:** When an administrator responds to an inquiry, a targeted notification is delivered to the student athlete.

---

### 5.10 Complete Frontend System & Component Hierarchy

The frontend follows a clean, componentized React 19 architecture:

```
src/
├── main.jsx                  # Application entry point
├── App.jsx                   # Master state container, polling heartbeat, tab switcher
├── api.js                    # Axios API client, endpoints, interceptors
├── imageHelper.js            # Unsplash image fallback and initials generator
├── index.css                 # CSS Custom Properties, Dark/Light tokens, animations
└── components/
    ├── Navbar.jsx            # Top classic header, role badges, search popover, quick roles
    ├── DashboardView.jsx     # Executive KPI cards, live match spotlight, quick shortcuts
    ├── ScoreboardView.jsx    # Live scoring pad, commentary timeline, sport quick actions
    ├── PlayersView.jsx       # Athletic directory, sport-specific metrics, player cards
    ├── CandidateDetailPage.jsx # Dedicated full-page dossier, biometrics, fitness bars
    ├── TournamentsView.jsx   # Knockout brackets, tournament creation modal
    ├── TeamsView.jsx         # Squad rosters, Add Team modal for Organizers
    ├── BookingsView.jsx      # Ground calendar, booking approvals, conflict checks
    ├── EquipmentView.jsx     # Multi-sport gear inventory, issue approvals, restocking
    ├── CertificatesView.jsx  # Merit certificates, UUID verification, print-to-PDF
    ├── AttendanceView.jsx    # Match-based round-figure attendance, fitness evaluation
    ├── FeedbackView.jsx      # Support grievances, category filters, admin reply modal
    ├── RegisterCandidateModal.jsx # ACID user + athlete onboarding form
    ├── MobileAppSection.jsx  # Bottom responsive card, dynamic QR code, 1-click copy
    └── SearchDetailModal.jsx # Quick inspect modal fallback
```

---

### 5.11 Dynamic Sports-Specific Data Formatting Engine

To prevent unrealistic and conflicting data displays (such as generic "Runs / Goals" labels), the frontend implements dynamic sport-aware formatting helper functions:

```javascript
const getPrimaryStatLabel = (sportName) => {
  const sport = (sportName || '').toLowerCase();
  if (sport.includes('cricket')) return 'Career Runs';
  if (sport.includes('foot') || sport.includes('soccer')) return 'Goals Scored';
  if (sport.includes('badminton') || sport.includes('tennis')) return 'Match Wins';
  if (sport.includes('basket')) return 'Points Scored';
  return 'Primary Metric';
};

const getSecondaryStatLabel = (sportName) => {
  const sport = (sportName || '').toLowerCase();
  if (sport.includes('cricket')) return 'Wickets Taken';
  if (sport.includes('foot') || sport.includes('soccer')) return 'Key Assists';
  if (sport.includes('badminton') || sport.includes('tennis')) return 'Tournament Titles';
  if (sport.includes('basket')) return 'Assists & Rebounds';
  return 'Secondary Metric';
};
```

This ensures that Cricket profiles display realistic batting averages and wicket tallies (e.g., 846 runs, 42 wickets), Football profiles display goals and assists (e.g., 14 goals, 8 assists), and Badminton profiles display match victories and tournament titles.

---

## Chapter 6: Comprehensive Test Matrix & Automated QA Verification

The system was verified through automated testing across all layers (System checks, migrations, frontend lint/build, and backend DRF test suites):

### 6.1 Automated Verification Commands & Results

| Verification Level | Exact Command Executed | Result / Output | Status |
| :--- | :--- | :--- | :--- |
| **System Architecture Check** | `python manage.py check` | `System check identified no issues (0 silenced).` | **PASSED** |
| **Database Migration Integrity** | `python manage.py makemigrations --check --dry-run` | `No changes detected` | **PASSED** |
| **Database Seeding Idempotence** | `python seed_data.py` | Exit Code `0`. Successfully seeded multi-sport entities, accounts, and attendance. | **PASSED** |
| **Frontend Code Quality & Lint** | `cmd.exe /c "cd frontend && npm run lint"` | `0 errors, 162 warnings` | **PASSED** |
| **Frontend Production Bundler** | `cmd.exe /c "cd frontend && npm run build"` | Built in `893ms`, `0 errors` | **PASSED** |
| **Comprehensive DRF Test Suite** | `python manage.py test api` | **`Ran 43 tests in 244.930s. OK`** (43 passed, 0 failures, 0 errors) | **PASSED** |

### 6.2 Master Test Suite Coverage (43 Automated DRF Tests)

| Test ID / Group | Target Module | Scope & Assertion Description | HTTP / Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`test_auth01` - `04`** | Authentication | Login returns access & refresh JWT; `/api/auth/me/` validates user identity and role. | HTTP 200 OK, valid JWT | Verified | ✔ Passed |
| **`test_auth05`** | Authentication | Public registration (`POST /api/auth/register/`) forces `role = PLAYER`. Unauthorized roles blocked. | HTTP 201 Created as PLAYER | Verified | ✔ Passed |
| **`test_auth06`** | Authentication | Client attempting to register as `ADMIN` or `ORGANIZER` is overridden or rejected. | Forced to `PLAYER` | Verified | ✔ Passed |
| **`test_auth07`** | Authentication | Token refresh endpoint (`/api/auth/token/refresh/`) issues fresh access token. | HTTP 200 OK, new access | Verified | ✔ Passed |
| **`test_auth08`** | Authentication | Expired or invalid Bearer token fails validation. | HTTP 401 Unauthorized | Verified | ✔ Passed |
| **`test_eq01` - `03`** | Equipment | Central inventory CRUD; sport dropdown loaded dynamically from database. | Dynamic sport linkage | Verified | ✔ Passed |
| **`test_eq04`** | Equipment | Coach creates equipment issue; bound automatically to coach and assigned Organization. | Status `PENDING_ORG` | Verified | ✔ Passed |
| **`test_eq05`** | Equipment | Organization forwards requirement to Admin (`PENDING_ADMIN`). | Status updated | Verified | ✔ Passed |
| **`test_eq06`** | Equipment | Admin approves request; `available_quantity` decrements atomically. | Stock reduced by quantity | Verified | ✔ Passed |
| **`test_eq07`** | Equipment | Admin approval rejected when requested quantity exceeds available stock. | HTTP 400 Bad Request | Verified | ✔ Passed |
| **`test_eq08`** | Equipment | Returning equipment transitions status to `RETURNED` and restores available stock. | Stock restored | Verified | ✔ Passed |
| **`test_eq09`** | Equipment | Duplicate return API call does not double-restock inventory. | Re-return blocked | Verified | ✔ Passed |
| **`test_eq10`** | Equipment | Repeated approval call does not double-decrement inventory. | Double-decrement blocked | Verified | ✔ Passed |
| **`test_upg01`** | Search | `GET /api/search/?q=...` returns live database records across Players, Coaches, and Orgs. | Matching records returned | Verified | ✔ Passed |
| **`test_upg02`** | Organizations | Admin creates and removes Organization records with coordinators. | CRUD complete | Verified | ✔ Passed |
| **`test_upg03`** | Coaches | Organizer appoints coach; backend verifies target user possesses `role = COACH`. | Appointment persisted | Verified | ✔ Passed |
| **`test_upg04`** | Attendance | Round-figure match count validation ($0 \le \text{played} \le \text{scheduled}$); non-negative tallies. | Round-figure integer saved | Verified | ✔ Passed |
| **`test_upg05`** | Facilities | Ground booking restricted strictly to `ORGANIZER`; Coach/Player attempts blocked. | HTTP 403 Forbidden | Verified | ✔ Passed |
| **`test_upg06`** | Inquiries | Role-routed feedback: Coach $\to$ Org, Org $\to$ Admin, Player $\to$ Coach/Org. | Isolated by role | Verified | ✔ Passed |
| **`test_sec01`** | Security | Cross-user isolation: Players cannot read or tamper with other players' test reports. | Data filtered to owner | Verified | ✔ Passed |
| **`test_sec02`** | Security | Players cannot mutate equipment, facility bookings, or match scores. | HTTP 403 Forbidden | Verified | ✔ Passed |
| **`test_sec03`** | Security | Coaches cannot call Admin or Organization management endpoints. | HTTP 403 Forbidden | Verified | ✔ Passed |
| **`test_sec04`** | Security | Payload parameter tampering (forging `organization` or `booked_by`) overridden server-side. | Identity locked to session | Verified | ✔ Passed |
| **`TC24` - `TC43`** | Platform | Live scoring, commentary timeline, UUID certificate verification, and tournament fixtures. | Endpoints responsive | Verified | ✔ Passed |

---

## Chapter 7: Examiner Viva Guide & Active Authentication Credentials

### 7.1 Active User Credentials & Registration Flow
Users can sign in using pre-seeded department accounts or create new athlete accounts via the registration interface:

#### Verified Seeded Profile Accounts (Department Personas)
| Role | Username | Password | Full Name | Department / Persona |
| :--- | :--- | :--- | :--- | :--- |
| **👑 Admin** | `admin` | `admin123` | Prof. Rajesh Mehta | Chief Sports Director & Administrative Head |
| **🏢 Organization** | `organizer_amit` | `organizer123` | Amit Sharma | Inter-College Sports Coordinator (GTU State Federation) |
| **📋 Coach** | `coach_rahul` | `coach123` | Rahul Prajapati | Senior Cricket & Athletics Coach (BCCI Level 2) |
| **⚡ Player** | `player_sahil` | `player123` | Sahil Shankhala | All-Rounder Cricket Captain & Football Forward |
| **⚡ Player** | `player_rohit` | `player123` | Rohit Verma | Pace Bowler & Basketball Point Guard |
| **⚡ Player** | `player_priya` | `player123` | Priya Patel | Badminton State Gold Medalist & Singles Champion |

*Note: All temporary test accounts (`temp*`) have been deleted. Public user registration directly creates authenticated `PLAYER` accounts that log in with the exact chosen username and password.*

### 7.2 Key Viva Questions & Model Answers

**Q1: How do the frontend and backend communicate across different network ports?**  
> *"Sir, frontend Vite dev server `port 5173` par chalta hai aur backend Django `port 8000` par chalta hai. Humne **django-cors-headers** middleware configure kiya hai jo browser ke pre-flight `OPTIONS` request ko accept karke `Access-Control-Allow-Origin` headers return karta hai. Frontend standard **RESTful HTTP (GET, POST, PUT, DELETE)** calls bhejta hai aur backend se JSON payloads consume karta hai."*

**Q2: Page change hone par bina reload ke navigation kaise kaam karta hai?**  
> *"Sir, hamara project ek **Single Page Application (SPA)** hai. Hamne `App.jsx` me top-level `activeTab`, `selectedCandidate`, aur `previousTab` state manage kiya hai. Navbar ya kisi card par click karne par React state update hoti hai aur conditional rendering ke through wahi component mount hota hai bina browser ko full refresh kiye."*

**Q3: Search result par click karne par candidate ka page kaise khulta hai?**  
> *"Sir, `Navbar.jsx` me search bar live backend endpoint `GET /api/search/?q=...` ko call karta hai jo database se matching Players, Coaches aur Organizations fetch karta hai. Click hote hi `onSelectCandidate(candidate)` callback trigger hota hai. `App.jsx` current tab ko `previousTab` me save karta hai aur `activeTab` ko `'candidate-detail'` me set karta hai. `CandidateDetailPage.jsx` component khul jata hai jisme candidate ka pura dossier, realistic sports stats, fitness report bars aur coach history show hoti hai."*

**Q4: Admin ka confidential data Organizer se kaise secure rakha gaya hai?**  
> *"Sir, humne Django ViewSets me **`get_queryset()` level filtering** lagayi hai. `FeedbackViewSet` aur `NotificationViewSet` me query check karti hai ki requesting user ka role kya hai. Organizer ko sirf uske role ke notifications aur inquiries milti hain, jabki Admin ki sensitive grievances aur system escalations non-admin users ke liye database query level par hi block ho jati hain."*

**Q5: Equipment request ka lifecycle kaise work karta hai?**  
> *"Sir, Equipment request 4-stage lifecycle follow karta hai: Coach requirement submit karta hai (`PENDING_ORG`), Organizer use review karke Admin ko forward karta hai (`PENDING_ADMIN`), Admin stock availability verify karke Approve karta hai (`APPROVED`), jisse available quantity atomically decrement hoti hai. Item return hone par Admin use `RETURNED` mark karta hai aur stock automatically restore ho jata hai."*

**Q6: Round-figure attendance calculation ka kya rule hai?**  
> *"Sir, agar kisi tournament me 5 matches scheduled the aur player ne 3 matches khele, toh attendance record me exact integer `matches_played = 3` aur `matches_scheduled = 5` save hota hai, na ki fractional number ya simple present/absent flag. Saath hi drills attended aur practice matches count bhi alag columns me save hote hain bina match count ko overwrite kiye."*

---

## Chapter 8: Conclusion & Future Scope

### 8.1 Conclusion
The Sports Complex Management System successfully accomplishes all project goals outlined by the Gujarat Technological University (GTU) BCA Semester 5 syllabus. By bridging athletic operations with modern web technologies (React 19, Vite, Django 6.1, DRF, and SQLite 3), the platform eliminates scheduling conflicts, automates inventory audits, safeguards confidential communications, and delivers an intuitive, examiner-ready sports administration portal.

### 8.2 Future Scope
1. **AI-Driven Biometric Talent Scouting:** Using computer vision and machine learning to analyze athlete sprint posture and ball delivery speeds.
2. **Payment Gateway Integration:** Integrating Razorpay / UPI for online facility bookings and tournament entry fee payments.
3. **RFID Arena Turnstiles:** Hardware integration with smart stadium gates for automated biometric attendance.
4. **Automated WhatsApp Alerts:** Dispatching instant match score updates and tournament schedules to athletes' phones.

---

*Report updated and compiled on October 30, 2026.*
