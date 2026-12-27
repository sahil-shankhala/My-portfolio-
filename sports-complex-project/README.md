# 🏆 Sports Complex Management System

A Centralized Athletic Operations, Multi-Sport Tournament Administration, Round-Figure Attendance, and Facility Management Platform.

---

## ⚡ 1-Click Master Setup & Launch (Any Windows PC)

Aapko kisi bhi system par project zip extract karne ke baad sirf ek file run karni hai:

👉 **`MASTER_START.bat`** (ya **`run_all.bat`**)

### 🛠️ Yeh Master Script Automatically Kya Karta Hai?
1. **Environment Check**: Check karta hai ki PC par Docker hai ya Python + Node.js.
2. **Auto-Dependency Install**:
   - Agar Python packages (Django, DRF, JWT, CORS) missing hain, toh unhe automatically install karta hai (`pip install -r backend/requirements.txt`).
   - Agar Frontend packages missing hain, toh unhe `npm install` karta hai.
3. **Database Migration & Auto-Seed**:
   - Relational SQLite database (`backend/db.sqlite3`) par migrations apply karta hai.
   - Demo data, matches, aur teams automatically verify/seed karta hai.
4. **All 3 Services Launch**:
   - **Frontend Web Portal** (`http://localhost:5173`)
   - **Backend REST API** (`http://localhost:8000/api/`)
   - **SQL Database Visualizer (GUI)** (`http://localhost:8080`)
5. **Auto Browser Launch**:
   - Web application aur SQL database viewer ko default browser me auto-open karta hai.

---

## 🌐 Application Access Endpoints

| Portal / Service | Port | Local URL | Description |
| :--- | :--- | :--- | :--- |
| **Frontend Web App** | `5173` | [http://localhost:5173](http://localhost:5173) | Main Athletic Portal (Scoreboard, Teams, Attendance, etc.) |
| **SQL Database Visualizer** | `8080` | [http://localhost:8080](http://localhost:8080) | Interactive SQL Visualizer for Examiner Viva (Tables, DDL, Queries) |
| **Backend REST API** | `8000` | [http://localhost:8000/api/](http://localhost:8000/api/) | Django REST Framework Root Endpoints |
| **Django Administration** | `8000` | [http://localhost:8000/admin/](http://localhost:8000/admin/) | Super Admin Control Panel (`admin` / `admin123`) |

---

## 📁 Key Files & Launchers

- **`MASTER_START.bat`**: Master 1-Click setup & runner (Works on any PC with or without Docker).
- **`open_sql_web_viewer.bat`**: Standalone visual database viewer for viva demonstration.
- **`open_sql_database.bat`**: Command-line interactive SQL query runner.
- **`docker_start.bat`**: Dedicated Docker multi-container runner.
- **`Sports_Complex_Management_Project_Report.pdf`**: Complete Academic Project Report.
- **`Sports_Complex_Management_System_Presentation.pdf`**: Project Viva Presentation Slides.
