# 🏆 Sports Complex Management System
### BCA SEM – (5) Minor Project • Gujarat Technological University (GTU) Guidelines

**Project Authors:**
- **Prajapati Rahul** — Enrollment No: `243180601080`
- **Shankhala Sahil** — Enrollment No: `243180601095`

---

## 📌 1. Project Overview & Objectives
**Sports Complex Management System (SCMS)** is an enterprise collegiate sports platform developed to streamline and digitize athletic operations, equipment inventory, ground reservations, tournament fixtures, athlete dossiers, and round-figure attendance.

Traditional paper records and spreadsheets lead to facility double-booking, gear loss, delayed communication, and inaccurate tracking. SCMS addresses these issues through **JWT Authentication, Strict Role-Based Access Control (4 Roles), Equipment Lifecycle Approvals, Round-Figure Attendance Sheets, Exclusive Facility Reservations, Live Scoreboards, and Verifiable Certificates**.

---

## 👥 2. Role-Based Access Control (RBAC) Matrix

The system enforces four distinct user roles with strict backend database and endpoint permissions:

| Permission / Action | 👑 ADMIN (Sports Director) | 🏢 ORGANIZER ("Organization") | 📋 COACH (Tactical Lead) | ⚡ PLAYER (Athlete) |
| :--- | :---: | :---: | :---: | :---: |
| **System Administration & Org CRUD** | **Full Access** (`/api/organizations/`) | Read-Only | Read-Only | Read-Only |
| **Coach Appointment** | View | **Appoint / Unassign** (`assign_coach`) | Read-Only | No Access |
| **Facility / Ground Reservation** | Update / Manage | **Exclusive Booking** (`POST /api/bookings/`) | Read-Only (403 Forbidden) | Read-Only (403 Forbidden) |
| **Equipment Inventory Control** | Add / Restock / Set Stock | Read-Only | Read-Only | Read-Only |
| **Equipment Request Lifecycle** | **Final Approval / Return** | **Review & Forward to Admin** | **Submit Requirement** | No Access |
| **Attendance Sheet Logging** | Full Access | Read-Only | **Record Round-Figure Counts** | Personal Read-Only |
| **Physical Test Reports** | Full Access | Read-Only | **Record Conditioning Scores** | Personal Read-Only |
| **Match Live Scoring & Commentary** | Allowed | Allowed | **Primary Scorer** | Read-Only |
| **Live Search & Dossier View** | Global Search | Global Search | Global Search | Global Search |
| **Inquiry / Feedback Target** | Receives Org Inquiries | Receives Coach/Player Inquiries | Receives Player Inquiries | Submits Inquiries |
| **Public Registration Role** | Blocked | Blocked | Blocked | **Allowed (`PLAYER` only)** |

---

## 🔑 3. Seeded User Accounts & Authentication

The database comes fully seeded with realistic sports accounts across Cricket, Football, Badminton, Basketball, and Athletics. Newly registered athletes sign in using the exact username and password chosen at registration time.

### Active Seeded Accounts
| Role | Username | Password | Full Name | Description |
| :--- | :--- | :--- | :--- | :--- |
| **👑 Admin** | `admin` | `admin123` | Prof. Rajesh Mehta | Chief Sports Director & Administrative Head |
| **🏢 Organization** | `organizer_amit` | `organizer123` | Amit Sharma | Inter-College Sports Events Coordinator (GTU Federation) |
| **📋 Coach** | `coach_rahul` | `coach123` | Rahul Prajapati | Senior Cricket & Athletic Coach (BCCI Level 2) |
| **⚡ Player** | `player_sahil` | `player123` | Sahil Shankhala | All-Rounder Cricket Captain & Football Forward |
| **⚡ Player** | `player_rohit` | `player123` | Rohit Verma | Pace Bowler & Basketball Point Guard |
| **⚡ Player** | `player_priya` | `player123` | Priya Patel | Badminton State Gold Medalist & Singles Champion |

*Note: All temporary test accounts (`temp*`) have been removed from the system. Users sign in with their designated credentials or newly registered accounts.*

---

## 🔄 4. Core System Workflows

### 1. Authentication & Token Lifecycle
- **Unauthenticated Fresh Start**: On initial page load, users begin in an unauthenticated guest state. The frontend never defaults or silently assumes an Admin identity.
- **JWT Issuance**: Logging in via `POST /api/auth/login/` validates credentials and returns SimpleJWT `access` and `refresh` tokens.
- **Session Verification & Refresh**: On reload, stored tokens in `localStorage` are verified against `GET /api/auth/me/`. Expired tokens automatically refresh via `POST /api/auth/token/refresh/`. If refresh fails, invalid credentials are wiped and the user is redirected to the login view.
- **Safe Logout**: Logging out clears `sports_token`, `sports_refresh_token`, and user state from `localStorage`, immediately rendering the unauthenticated view.
- **Registration Safeguard**: Public signup (`POST /api/auth/register/`) is strictly restricted to creating `PLAYER` accounts. High-privilege roles cannot be selected publicly.

### 2. Equipment Management Lifecycle
The equipment module follows a 4-stage lifecycle ensuring complete inventory accountability:
1. **Requirement Submission (Coach)**: Coach selects sport and equipment, submitting a request with quantity, expected return date, and remarks. Status is initialized to `PENDING_ORG` and bound to the coach's appointed organization.
2. **Organization Review (Organizer)**: The organization reviews requests submitted by their assigned coaches and can **Forward to Admin** (`PENDING_ADMIN`) or reject with remarks.
3. **Admin Final Approval (Admin)**: Admin inspects forwarded requests. Approval is denied if `available_quantity < requested_quantity` or if gear is marked out of stock. Upon approval, stock decrements atomically by the requested quantity and status transitions to `APPROVED`.
4. **Return & Restocking (Admin / Issue Manager)**: When returned, the record transitions to `RETURNED`, saving `returned_date` and restoring available stock atomically. Double-return or duplicate approval API calls are strictly blocked by state machine guards.
5. **Equipment Inventory Removal (Admin)**: Administrators can permanently delete/remove obsolete or damaged equipment items from central inventory with one-click confirmation (`DELETE /api/equipment/{id}/`).

### 3. Unified Round-Figure Attendance
- **Integer Match Tracking**: If 5 matches are scheduled and a player participates in 3, the attendance record stores `matches_scheduled = 5` and `matches_played = 3` (integer), avoiding misleading day-present booleans.
- **Multi-Category Logging**: Tracks `drills_attended` (count), `practice_matches` (count), and `selection_status` (`SELECTED`, `RESERVE`, `RESTED`, `BENCHED`).
- **Server-Side Validation**: Ensures $0 \le \text{matches\_played} \le \text{matches\_scheduled}$ and non-negative drill/practice tallies.
- **Role Isolation**: Only `COACH` and `ADMIN` can mark or bulk-save attendance. Players have read-only access to their own attendance records.

### 4. Facility / Ground Booking
- **Exclusive Booking Role**: Facility reservations (`POST /api/bookings/`) are strictly restricted to `ORGANIZER`. Any booking attempt by Coaches or Players is rejected with HTTP 403 Forbidden.
- **Conflict Prevention**: Double-booking on identical grounds, dates, and time slots is blocked by server-side schedule conflict checks.

### 5. Live Search & Dedicated Candidate Dossier
- **Real Database Search**: The global search bar queries `GET /api/search/?q=...`, returning real Players, Coaches, and Organizations from SQLite records.
- **Full-Page Dossier**: Clicking any search result opens `CandidateDetailPage.jsx` displaying genuine biometrics, physical test bars, verified credentials, and coach history (teams led, win %, specialization, reviews) without synthetic fallback numbers.

### 6. Organization & Coach Management
- **Organization Management**: Administrators create and remove Organizations (`/api/organizations/`).
- **Coach Appointment**: An Organizer appoints a Coach from verified coach accounts via `POST /api/organizations/{id}/assign_coach/`.
- **Validation**: The backend verifies that the appointed user possesses `role = 'COACH'`. Appointments persist across browser refreshes.

### 7. Hierarchical Inquiries & Support Routing
- **Multi-Tenant Routing**:
  - Coach $\to$ `ORGANIZER`
  - Organizer $\to$ `ADMIN`
  - Player $\to$ `COACH` or `ORGANIZER`
- **Privacy Isolation**: Server-side filtering in `FeedbackViewSet.get_queryset` ensures non-admin users only view inquiries sent by them or addressed to their role.

---

## 🚀 5. Quick Start & Setup Instructions

### Option A: 1-Click Batch Execution (Windows)
- **Run Everything**: Double-click `run_all.bat` (Starts backend on port 8000 and frontend on port 5173).
- **Run Backend Only**: Double-click `run_backend.bat`.
- **Run Frontend Only**: Double-click `run_frontend.bat`.
- **Run Mobile App**: Double-click `run_mobile.bat`.

### Option B: Step-by-Step Command Line Execution

1. **Install Dependencies**:
   ```cmd
   rem Backend dependencies
   pip install -r backend/requirements.txt

   rem Frontend dependencies
   cd frontend
   npm install
   cd ..

   rem Mobile app dependencies (Optional)
   cd mobile_app
   npm install
   cd ..
   ```

2. **Database Migrations & Seeding**:
   ```cmd
   cd backend
   python manage.py migrate
   python seed_data.py
   cd ..
   ```

3. **Run Backend Server**:
   ```cmd
   cd backend
   python manage.py runserver 0.0.0.0:8000
   ```

4. **Run Frontend Portal**:
   ```cmd
   cd frontend
   npm run dev -- --host 0.0.0.0 --port 5173
   ```

5. **Run Mobile App (Expo)**:
   ```cmd
   cd mobile_app
   npx expo start
   ```

---

## 🧪 6. Automated Testing & Final QA Results

The system underwent a comprehensive debugging and regression audit:

```cmd
rem 1. Django System Architecture Check
python manage.py check
# Output: System check identified no issues (0 silenced).

rem 2. Migration Drift Check
python manage.py makemigrations --check --dry-run
# Output: No changes detected

rem 3. Frontend Lint Check
cmd.exe /c "cd frontend && npm run lint"
# Output: 0 errors, 162 warnings

rem 4. Frontend Production Build Check
cmd.exe /c "cd frontend && npm run build"
# Output: Built in 893ms, 0 errors

rem 5. Full Backend Automated Test Suite
python manage.py test api
# Output: Ran 43 tests in 244.930s. OK (43 passed, 0 failed, 0 errors)
```

### Test Suite Coverage (43 Tests Total):
- **Authentication & RBAC (`test_auth01` - `test_auth08`)**: Login, token refresh, role validation, public registration lockdown, profile access.
- **Equipment Lifecycle (`test_eq01` - `test_eq10`)**: Dynamic sports, stock decrement, duplicate return defense, coach requirement submission, organizer review, admin approval.
- **Upgrades & Workflows (`test_upg01` - `test_upg06`)**: Live search across models, Admin Org CRUD, coach appointment validation, round-figure attendance bounds, exclusive ground booking enforcement, inquiry role routing.
- **Security Negative Tests (`test_sec01` - `test_sec04`)**: Cross-user data isolation, player privilege limits, coach role boundary enforcement, parameter tampering defense.

---

## 🛠️ 7. Technology Stack

- **Frontend**: React 19, Vite, Lucide Icons, Axios, Canvas-Confetti, Modern Responsive CSS.
- **Mobile Client**: React Native, Expo SDK, Cross-platform iOS/Android/Web.
- **Backend**: Python 3.14+, Django 6.1+, Django REST Framework (DRF), SimpleJWT.
- **Database**: SQLite 3 (Development) / PostgreSQL (Production ready).
- **Authentication**: JWT (JSON Web Tokens) with stateless verification and token refresh.

---

## 📡 8. REST API Endpoints Summary

| Endpoint | Method | Allowed Roles | Description |
| :--- | :--- | :--- | :--- |
| `/api/auth/login/` | `POST` | Public | Authenticate user & return JWT tokens |
| `/api/auth/register/` | `POST` | Public | Register new player account (`role = PLAYER`) |
| `/api/auth/me/` | `GET` | Authenticated | Validate token & retrieve current profile |
| `/api/auth/token/refresh/` | `POST` | Public | Refresh expired access token |
| `/api/search/` | `GET` | Authenticated | Global search across players, coaches, and organizations |
| `/api/organizations/` | `GET, POST, DELETE` | Admin (Write) | Create, list, or remove organizations |
| `/api/organizations/{id}/assign_coach/` | `POST` | Organizer, Admin | Appoint or unassign coach for organization |
| `/api/equipment/` | `GET, POST, PUT` | Admin (Write) | Manage multi-sport equipment inventory |
| `/api/equipment-issues/` | `GET, POST` | Coach, Org, Admin | Submit requirement, review, or list equipment issues |
| `/api/equipment-issues/{id}/change_status/` | `POST` | Org, Admin | Forward to Admin, Approve with stock check, or Mark Returned |
| `/api/attendance/` | `GET, POST` | Coach, Admin (Write) | Round-figure match attendance logging |
| `/api/attendance/bulk_save/` | `POST` | Coach, Admin | Batch submit attendance sheet |
| `/api/bookings/` | `GET, POST` | Organizer (Booking) | Facility calendar & exclusive ground booking |
| `/api/player-tests/` | `GET, POST` | Coach, Admin (Write) | Record physical test metrics and coach remarks |
| `/api/matches/` | `GET, POST` | Coach, Org, Admin | Match fixtures & live scoring |
| `/api/feedback/` | `GET, POST` | Authenticated | Hierarchical support inquiries & feedback |
| `/api/certificates/verify/` | `GET` | Public | Verify digital credentials by code |
| `/admin/` | `GET` | Superuser | Built-in Django Admin Interface |
