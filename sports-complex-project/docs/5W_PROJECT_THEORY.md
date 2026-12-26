# Sports Complex Management System — 5W Architectural & Viva Guide
**Framework:** 5W Concept (What, Why, Where, When, Who/How)  
**Authors:** Prajapati Rahul (243180601080) & Shankhala Sahil (243180601095)  
**Curriculum:** BCA Semester 5 — Gujarat Technological University (GTU)

---

## 📌 Index of 5W Core Concepts
1. [API (Application Programming Interface) & REST Architecture](#1-api-application-programming-interface--rest)
2. [Frontend Architecture (React.js 19 & Single Page Application)](#2-frontend-architecture-reactjs--spa)
3. [Backend Architecture (Python 3.14 & Django REST Framework)](#3-backend-architecture-django-rest-framework)
4. [Page Transition (Zero-Reload State Switching)](#4-page-transition-seamless-ui-switching)
5. [Page Redirection & Auth Route Guards (4-Role Matrix)](#5-page-redirection--auth-guards)
6. [Database & ORM (16 Relational Models)](#6-database--django-orm)
7. [JWT (JSON Web Token) Security & Stateless Sessions](#7-jwt-authentication--security)
8. [Live Scoreboard & Polling Engine](#8-live-scoreboard--real-time-data-engine)
9. [Equipment Lifecycle & Exclusive Ground Booking Rules](#9-equipment-lifecycle--ground-booking-rules)
10. [Round-Figure Attendance & Live Database Search](#10-round-figure-attendance--live-search)
11. [Viva Rapid-Fire Questions & Answers for External Examiners](#11-viva-rapid-fire-qa-for-examiner)

---

## 1. API (Application Programming Interface & REST)

### 🔹 WHAT (Yeh Kya Hai?)
API (Application Programming Interface) do alag-alag software systems ke beech ek **bridge / messenger** ka kaam karta hai. Hamare project me **RESTful API** use hui hai, jo standard HTTP methods (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`) aur **JSON (JavaScript Object Notation)** format ke zariye Frontend (React) aur Backend (Django) ke beech data exchange karti hai.

### 🔹 WHY (Iski Zaroorat Kyu Hai / Kyu Use Kiya?)
- **Decoupled Architecture:** Agar kal ko hume React Web App ke alawa Android App, iOS App, ya Smart Watch App banani ho, toh backend ko badalna nahi padta. Ek hi API sabhi clients ko data serve karti hai.
- **Speed & Bandwidth Savings:** Traditional website me har click par poora HTML page dobara load hota tha. API sirf zaroori raw JSON data bhejti hai (kuch kilobytes), jisse app superfast ho jati hai.
- **Stateless Nature:** Server par session memory clutter nahi hoti; har request independent hoti hai.

### 🔹 WHERE (Hamare Project Me Kahan Hai?)
- **Backend Routing:** `backend/api/urls.py` aur `backend/api/views.py` (DefaultRouter registered endpoints jaise `/api/matches/`, `/api/players/`, `/api/bookings/`, `/api/certificates/`).
- **Frontend Consumer:** `frontend/src/api.js` jahan Axios HTTP client configure hai, jo `http://localhost:8000/api/` se data fetch karta hai.

### 🔹 WHEN (Kab Run / Trigger Hota Hai?)
- Jab user browser open karta hai (Dashboard stats fetch karne ke liye).
- Jab user kisi match ka live score update karta hai (`POST /api/matches/{id}/update_score/`).
- Jab koi player ground slot reserve karta hai (`POST /api/bookings/`).
- Jab certificate verify hota hai (`GET /api/certificates/verify/?code=...`).

### 🔹 WHO / HOW (Kaun Use Karta Hai & Kaise Kaam Karta Hai?)
- **Who:** Frontend React Client, Mobile Expo App, aur External QR Code Scanner.
- **How:** 
  1. Client Axios ke zariye request bhejta hai: `POST /api/auth/login/` with `{ username, password }`.
  2. Django ViewSet use parse karta hai, validate karta hai, aur JSON response bhejta hai: `{ "access": "eyJhbG...", "user": {...} }`.

---

## 2. Frontend Architecture (React.js & SPA)

### 🔹 WHAT (Yeh Kya Hai?)
Frontend application ka woh visible hissa (Presentation Layer) hai jiske saath user interact karta hai. Humne **React.js 19** aur **Vite** ka use kiya hai jo ek **Single Page Application (SPA)** framework hai.

### 🔹 WHY (Kyu Use Kiya?)
- **Virtual DOM:** React poore DOM tree ko reload karne ke bajaye sirf usi card ya score text ko update karta hai jiska state badla ho.
- **Component Reusability:** Navbar, Scorecard, PlayerCard, BookingTable jaise components ko ek bar likhkar pure project me reuse kiya gaya hai.
- **Responsive & Dual Theme:** CSS custom properties ke zariye Light Mode aur Dark Mode ke beech instant switch hota hai bina page reload kiye.

### 🔹 WHERE (Hamare Project Me Kahan Hai?)
- `frontend/src/App.jsx` (Master layout and state container)
- `frontend/src/components/ScoreboardView.jsx` (Live match scores & commentary)
- `frontend/src/components/PlayersView.jsx` (Athlete profiles & fitness)
- `frontend/src/components/GroundBookingsView.jsx` (Turf slot bookings)
- `frontend/src/components/CertificatesView.jsx` (Digital verifiable credentials)
- `frontend/src/components/FeedbackView.jsx` (Inquiries & grievances)

### 🔹 WHEN (Kab Execute Hota Hai?)
- Client device ke web browser me jaise hi user `http://localhost:5173` open karta hai. JavaScript bundle download hota hai aur memory me execute hota hai.

### 🔹 WHO / HOW (Kaun Chalata Hai & Kaise Kaam Karta Hai?)
- **Who:** End users (Athletes, Coaches, Sports Directors, Visitors).
- **How:** React State hooks (`useState`, `useEffect`) data ko track karte hain. Jab bhi backend API se naya score aata hai, `setMatches()` call hota hai aur screen par instant live score show ho jata hai.

---

## 3. Backend Architecture (Django REST Framework)

### 🔹 WHAT (Yeh Kya Hai?)
Backend system ka core brain (Business Logic Layer) hai. Humne **Python 3.14** aur **Django 6.1 + Django REST Framework** use kiya hai jo secure server-side processing, database validation, aur authentication handle karta hai.

### 🔹 WHY (Kyu Use Kiya?)
- **High Security:** Django me Built-in CSRF protection, SQL injection prevention, PBKDF2 password hashing, aur Clickjacking defense pre-configured aate hain.
- **Rapid Development (Batteries Included):** Automatic Admin Dashboard (`/admin/`), powerful ORM, migration system, aur ViewSets jo CRUD operations 10x fast bana dete hain.
- **Python Power:** Future scope me Machine Learning (Player injury prediction, performance analytics) seamlessly integrate ho sakta hai.

### 🔹 WHERE (Hamare Project Me Kahan Hai?)
- `backend/sports_backend/settings.py` (Server configuration, JWT setup, CORS middleware).
- `backend/api/models.py` (Database schema definitions).
- `backend/api/views.py` (Business logic, custom action endpoints).
- `backend/api/serializers.py` (JSON translation & validation).

### 🔹 WHEN (Kab Kaam Karta Hai?)
- 24x7 background server process (`python manage.py runserver 0.0.0.0:8000`) ke roop me run hota hai aur client se aane wali har HTTP request ko process karta hai.

### 🔹 WHO / HOW (Kaun Control Karta Hai & Kaise Kaam Karta Hai?)
- **Who:** Server runtime aur Admin (Django Admin portal se data maintain karne ke liye).
- **How:** WSGI/ASGI server HTTP request receive karta hai -> `urls.py` route match karta hai -> `views.py` me logic execute hota hai -> ORM database se query fetch karta hai -> `serializers.py` JSON me convert karke client ko send karta hai.

---

## 4. Page Transition (Seamless UI Switching)

### 🔹 WHAT (Yeh Kya Hai?)
Page Transition ka matlab hai application me ek screen se doosri screen par jana (jaise Live Scoreboard se Player Details ya Ground Booking par switch karna) **bina browser ko refresh / reload kiye**.

### 🔹 WHY (Kyu Zaroori Hai?)
- **Zero Flickering / Instant Response:** Traditional Multi-Page Applications (MPA) me har link par click karne se screen white hoti hai aur reload hoti hai. Hamare project me transition **0.01 seconds** me smooth hoti hai.
- **State Preservation:** Page switch karte waqt user ka login state, dark mode preferences, aur active filters destroy nahi hote.

### 🔹 WHERE (Hamare Project Me Kahan Hai?)
- `frontend/src/App.jsx` ke andar conditional component rendering logic:
  ```jsx
  {activeTab === 'scores' && <ScoreboardView ... />}
  {activeTab === 'players' && <PlayersView ... />}
  {activeTab === 'bookings' && <GroundBookingsView ... />}
  ```
- `nav-tabs` button clicks jo `setActiveTab(tabId)` trigger karte hain.

### 🔹 WHEN (Kab Trigger Hota Hai?)
- Jab user top navigation bar me kisi bhi tab (Dashboard, Scoreboard, Teams, Tournaments, Equipment, etc.) par click karta hai.

### 🔹 WHO / HOW (Kaun Karta Hai & Kaise Kaam Karta Hai?)
- **Who:** React Component Router / State Controller.
- **How:** Browser browser-level network call nahi karta. React memory me `activeTab` variable ki value change hoti hai. Virtual DOM instantly naye view ko mount karta hai aur purane view ko unmount karta hai.

---

## 5. Page Redirection & Auth Guards (4-Role Matrix)

### 🔹 WHAT (Yeh Kya Hai?)
Page Redirection aur Access Control ka matlab hai user ko unke exact role (`ADMIN`, `ORGANIZER`, `COACH`, `PLAYER`) ke mutabiq views aur actions allow karna, unauthorized users ko block karna, aur unauthenticated visitors ko public view me rakhna.

### 🔹 WHY (Kyu Zaroori Hai?)
- **Security & Authorization:** Ek normal player equipment issue approve nahi kar sakta, coach ground book nahi kar sakta (exclusive to Organizer), aur unauthorized user confidential grievances access nahi kar sakta.
- **Unauthenticated Fresh Start:** Fresh load par system kisi ko by default Admin nahi banata. Valid credentials verify hone ke baad hi role-specific dashboard milta hai.
- **Public Registration Isolation:** Public signup (`/api/auth/register/`) se sirf `PLAYER` role create hota hai. Admin, Organizer ya Coach roles public registration se choose nahi kiye ja sakte.

### 🔹 WHERE (Hamare Project Me Kahan Hai?)
- **Frontend Role Guard:** `App.jsx`, `GroundBookingsView.jsx` (`canBook` flag sirf `ORGANIZER` ke liye active hota hai), `AttendanceView.jsx` (`canMark` sirf `COACH` aur `ADMIN` ke liye active hota hai).
- **Backend Permissions:** `backend/api/permissions.py` aur `backend/api/views.py` (`FacilityBookingViewSet.create` checks `user.profile.role == 'ORGANIZER'`).
- **Token Verification:** App mount hone par `GET /api/auth/me/` call hota hai. Expired token `/api/auth/token/refresh/` par bhej kar refresh hota hai; fail hone par `localStorage.clear()` chalta hai.

### 🔹 WHEN (Kab Trigger Hota Hai?)
- User login / logout button press karta hai.
- Fresh browser tab open hoti hai (token validation).
- Unauthorized user restricted endpoint call karne ki koshish karta hai (HTTP 403 Forbidden).

### 🔹 WHO / HOW (Kaun Control Karta Hai & Kaise Kaam Karta Hai?)
- **Who:** DRF Permissions, SimpleJWT, aur React Auth State.
- **How:**
  1. Login par SimpleJWT access token deta hai jo `localStorage.setItem('sports_token', ...)` me save hota hai.
  2. Har request me `Authorization: Bearer <token>` header attach hota hai.
  3. Logout par tokens aur user object wipe out hote hain aur page unauthenticated guest view me return hota hai.

---

## 6. Database & Django ORM (16 Relational Models)

### 🔹 WHAT (Yeh Kya Hai?)
Database persistent data storage layer hai jahan tables aur records save hote hain. **ORM (Object-Relational Mapping)** ek aisi technique hai jisme SQL queries manually likhne ke bajaye Python classes aur objects ke zariye database se baat ki jati hai (`Equipment.objects.filter(sport=sport)`).

### 🔹 WHY (Kyu Zaroori Hai?)
- **SQL Injection Safety:** Django ORM automated parameterized queries execute karta hai, jisse malicious SQL injection impossible ho jata hai.
- **Database Independence:** Development me **SQLite 3** use ho raha hai aur production me **PostgreSQL** switch kiya ja sakta hai bina application code change kiye.
- **Data Integrity:** Foreign Keys, CASCADE rules, aur unique constraints database level par enforce hote hain.

### 🔹 WHERE (Hamare Project Me Kahan Hai?)
- `backend/api/models.py` (16 Core Relational Models):
  1. `User` (Django built-in auth)
  2. `UserProfile` (Phone, avatar, bio, emergency contact, role: `ADMIN`, `ORGANIZER`, `COACH`, `PLAYER`)
  3. `Sport` (Name, category, icon, description)
  4. `Team` (Name, sport, coach, captain, standings)
  5. `PlayerDetail` (Biometrics, jersey number, career stats)
  6. `Tournament` (Championships, organizer, dates, prize pool, knockout brackets)
  7. `Match` (Teams, scores, status, commentary JSON)
  8. `Attendance` (Round-figure matches_scheduled, matches_played, drills, practice)
  9. `FacilityBooking` (Exclusive ground bookings by Organizers)
  10. `Equipment` (Sports gear inventory, available and total stock, condition)
  11. `EquipmentIssue` (4-stage lifecycle: PENDING_ORG, PENDING_ADMIN, APPROVED, RETURNED)
  12. `Certificate` (Verified credentials with unique alphanumeric codes)
  13. `Notification` (Broadcast & role-isolated alerts)
  14. `Feedback` (Multi-tenant inquiries: Coach->Org, Org->Admin, Player->Coach/Org)
  15. `Organization` (Sport organizations, coordinators, assigned coaches)
  16. `CoachHistory` (Teams led, win %, experience, specialization, reviews)
  17. `PlayerTestReport` (Physical conditioning, sprint, Yo-Yo, agility, coach remarks)
- `backend/db.sqlite3` (Physical SQLite database file).

### 🔹 WHEN (Kab Run Hota Hai?)
- Har API request par: Match score update, attendance mark, booking reservation, equipment checkout/return, certificate verification.

---

## 7. JWT Authentication & Security

### 🔹 WHAT (Yeh Kya Hai?)
JWT (JSON Web Token) ek compact, URL-safe cryptographic token format hai jisme user ki identity encoded hoti hai. Token 3 parts se banta hai: `Header.Payload.Signature`.

### 🔹 WHY (Kyu Zaroori Hai?)
- **Stateless:** Server ko memory me hazaron active users ke sessions store nahi karne padte. Server sirf token ka signature verify karta hai.
- **Cross-Domain & Mobile Friendly:** Web, Expo mobile app, aur external APIs teeno ek hi JWT token se authenticate ho sakte hain.

### 🔹 WHERE (Hamare Project Me Kahan Hai?)
- Backend: `rest_framework_simplejwt` in `backend/sports_backend/settings.py` & `backend/api/views.py`.
- Frontend: `frontend/src/api.js` ke Axios interceptor me:
  ```js
  api.interceptors.request.use((config) => {
    const token = localStorage.getItem('sports_token');
    if (token) config.headers.Authorization = `Bearer ${token}`;
    return config;
  });
  ```

---

## 8. Live Scoreboard & Polling Engine

### 🔹 WHAT (Yeh Kya Hai?)
Live Scoreboard feature matches ka current status (Runs, Wickets, Overs, Commentary, Goals, Points) screen par continuously update karta hai.

### 🔹 WHY (Kyu Zaroori Hai?)
- Stadium me ya campus me baitha student live score janne ke liye bar-bar page refresh na kare; score automatic update hota rahe.

### 🔹 WHERE & HOW (Hamare Project Me Kaise Kaam Karta Hai?)
- `frontend/src/App.jsx` ke andar **15-second background interval polling**:
  ```jsx
  useEffect(() => {
    const timer = setInterval(() => {
      sportsAPI.getMatches().then((res) => setMatches(res.data)).catch(() => {});
    }, 15000);
    return () => clearInterval(timer);
  }, []);
  ```
- Scorekeeper ya Coach jab score update karta hai, backend `Match` model me `updated_at` aur `commentary` update hota hai, jo agli polling cycle me sabhi connected screens par live show ho jata hai.

---

---

## 9. Equipment Lifecycle & Exclusive Ground Booking Rules

### 🔹 WHAT (Yeh Kya Hai?)
Equipment request ek 4-stage lifecycle follow karti hai taaki gear loss ya unaccounted checkout na ho. Facility / Ground Booking sirf `ORGANIZER` ("Organization") ke liye exclusively reserved hai.

### 🔹 WHY (Kyu Zaroori Hai?)
- **Auditable Inventory:** Coach direct inventory stock ko change nahi kar sakta; Admin review ke baad hi stock decrement hota hai.
- **Double Deduction Prevention:** Repeated approve ya return API calls par duplicate stock change na ho, iske liye strict state machine guards hain.
- **Ground Double-Booking Prevention:** Coaches ya Players grounds ko book karke scheduling conflicts create na karein, isliye `FacilityBookingViewSet` non-organizers ko HTTP 403 Forbidden deta hai.

### 🔹 WHERE & HOW (Kaise Kaam Karta Hai?)
1. **Coach Submission:** Coach equipment select karta hai (`POST /api/equipment-issues/`) -> Status `PENDING_ORG` initialize hota hai aur coach ke assigned Organization se link ho jata hai.
2. **Organization Forwarding:** Organizer review karta hai aur request ko Admin ko forward karta hai -> Status `PENDING_ADMIN`.
3. **Admin Final Approval:** Admin available stock verify karta hai (`available_quantity >= quantity`). Approve hone par stock atomic decrement hota hai aur status `APPROVED` hota hai. Agar stock kam ho, toh approval deny hota hai.
4. **Return & Restock:** Equipment return hone par Admin `RETURNED` mark karta hai aur stock automatically restore ho jata hai. Duplicate return call double restock nahi kar sakti.

---

## 10. Round-Figure Attendance & Live Database Search

### 🔹 WHAT (Yeh Kya Hai?)
- **Round-Figure Attendance:** Match attendance boolean present/absent ke bajaye exact scheduled aur played match count (integer) ke roop me record hoti hai.
- **Live Search Engine:** Global search bar (`GET /api/search/?q=...`) real SQLite database records se matching Players, Coaches aur Organizations search karta hai.

### 🔹 WHY (Kyu Zaroori Hai?)
- **Accurate Athlete Selection:** Agar 5 matches scheduled the aur player ne 3 khele, toh attendance 3/5 honi chahiye. Saath hi drills aur practice matches counts alag columns me save hote hain.
- **No Mock Search:** Mock directory array ke bajaye real database data display hota hai. Candidate dossier me genuine career stats aur coach history dikhti hai bina fake random numbers ke.

### 🔹 WHERE (Hamare Project Me Kahan Hai?)
- `backend/api/views.py` (`search_view`, `AttendanceViewSet.create`, `AttendanceViewSet.bulk_save`).
- `frontend/src/components/Navbar.jsx` (Debounced live API search query).
- `frontend/src/components/AttendanceView.jsx` (Unified sheet for matches, drills, and practice).

---

## 11. Viva Rapid-Fire Q&A for External Examiner

#### Q1: "What is the difference between REST API and traditional Web Pages?"
> **Answer:** Traditional web pages me server HTML page generate karke bhejta hai, jisse har request par page reload hota hai. REST API me server sirf lightweight JSON data send karta hai, aur frontend client (React) client-side render karta hai bina page refresh ke.

#### Q2: "What is an ORM and why did you use it in Django?"
> **Answer:** ORM stands for Object-Relational Mapping. Yeh hume SQL queries likhne ke bajaye Python code ke zariye database se interact karne deta hai (jaise `PlayerDetail.objects.filter(team=team)`). Yeh SQL Injection attacks ko rokti hai aur development fast banati hai.

#### Q3: "How does Page Transition work in your Single Page Application (SPA)?"
> **Answer:** Hamare frontend me React ka Virtual DOM use hota hai. Page transition ke dauran browser reload nahi hota; balki React state (`activeTab`) change hone par sirf respective component mount/unmount hota hai in 10-20 milliseconds.

#### Q4: "How is your application secured against unauthorized access?"
> **Answer:** Hum SimpleJWT (JSON Web Tokens) use kar rahe hain. Har API call ke header me Bearer token verify hota hai. 4 application roles (`ADMIN`, `ORGANIZER`, `COACH`, `PLAYER`) se backend viewset level par permissions enforce hoti hain. Public registration se sirf `PLAYER` role ban sakta hai.

#### Q5: "How does the Digital Certificate verification feature work?"
> **Answer:** Har certificate ko generate karte waqt ek globally unique UUID code (`GTU-SCMS-2026-CHAMP-01`) assign hota hai. Koi bhi third-party ya employer public endpoint `/api/certificates/verify/?code=...` par code enter karke ya QR scan karke certificate ki authenticity instantly verify kar sakta hai.

#### Q6: "How does the Equipment Request lifecycle protect against stock errors?"
> **Answer:** Equipment workflow 4 stages me divide hai: Coach request (`PENDING_ORG`) -> Organizer forward (`PENDING_ADMIN`) -> Admin approval (`APPROVED`, stock atomic decrement) -> Return (`RETURNED`, stock atomic restock). Agar requested quantity available stock se zyada ho toh Admin approval block ho jata hai. Saath hi duplicate approval ya duplicate return se double deduction/increase prevent hoti hai.

#### Q7: "What is the rule for Round-Figure Attendance?"
> **Answer:** Agar 5 matches scheduled hain aur player ne 3 khele, toh attendance record me exact integer `matches_played = 3` aur `matches_scheduled = 5` save hota hai, na ki fractional percentage ya present flag. Drills attended aur practice matches alag columns me save hote hain bina match count ko overwrite kiye. Modifying access strictly Coach aur Admin ke paas hai.

#### Q8: "Who can book grounds and facilities in the system?"
> **Answer:** Facility reservation (`POST /api/bookings/`) strictly `ORGANIZER` ("Organization") ke liye reserved hai. Agar Coach ya Player ground book karne ki koshish kare toh backend se HTTP 403 Forbidden return hota hai. Booking engine date, court aur time slot check karke double-booking conflict prevent karta hai.

