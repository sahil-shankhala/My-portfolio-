# 🐳 Sports Complex Management System - Docker Setup & Portability Guide

Is document me pure project ko **Docker container me chalane, portable banane, aur college viva me explain karne** ki complete details hain.

---

## 🚀 Quick Start (1-Click Run)

### Windows Users:
Sirf root folder me **`docker_start.bat`** par double click karein.
- Yeh automatically Docker containers (Backend + Frontend) build karke start kar dega.
- Browser me `http://localhost:5173` automatically open ho jayega.
- Stop karne ke liye: **`docker_stop.bat`** run karein.

### Linux / macOS Users:
Terminal me:
```bash
chmod +x docker_start.sh docker_stop.sh
./docker_start.sh
```
Stop karne ke liye:
```bash
./docker_stop.sh
```

---

## 🛠️ Manual Docker Commands

### 1. Build and Run All Services (Production Mode):
```bash
docker compose up --build -d
```

### 2. View Real-time Container Logs:
```bash
docker compose logs -f
```

### 3. Check Running Containers Status:
```bash
docker compose ps
```

### 4. Stop and Remove Containers:
```bash
docker compose down
```

### 5. Live Development Mode (Hot Reload):
Agar aap code edit kar rahe hain aur container me live reload chahte hain:
```bash
docker compose -f docker-compose.dev.yml up --build
```

---

## 🌐 Application Access Endpoints

| Service | Technology | Port | URL |
| :--- | :--- | :--- | :--- |
| **Frontend Web App** | React 19 + Vite + Nginx | `5173` | `http://localhost:5173` |
| **Backend REST API** | Django 5 + Django REST Framework | `8000` | `http://localhost:8000/api/` |
| **Django Admin Panel** | Django Administration | `8000` | `http://localhost:8000/admin/` |
| **SQL Database Visualizer** | Interactive SQL Web Studio | `8080` | `http://localhost:8080` |

---

## 🏗️ Architecture in Docker

```
                   +----------------------------------+
                   |           User Browser           |
                   |   (PC / Mobile Phone via LAN)   |
                   +-----------------+----------------+
                                     |
                                     | Port 5173
                                     v
                   +----------------------------------+
                   |    sports_complex_frontend       |
                   |  (Nginx Alpine - Reverse Proxy)  |
                   |   - Serves React Static Bundle   |
                   |   - Proxies /api/ requests       |
                   +-----------------+----------------+
                                     |
                                     | Internal Network (sports_net)
                                     | Port 8000
                                     v
                   +----------------------------------+
                   |     sports_complex_backend       |
                   |    (Python 3.12 - Django 5)      |
                   |   - REST API & JWT Authentication|
                   |   - Auto-migrates on startup     |
                   |   - Auto-seeds if empty          |
                   +-----------------+----------------+
                                     |
                                     v
                   +----------------------------------+
                   |     Persistent SQLite Volume     |
                   |     (backend/db.sqlite3)         |
                   +----------------------------------+
```

---

## 🎓 College Viva Guide: "Docker Setup & Portability"

### Q1: Aapne project ko Dockerize kyu kiya? (Why Docker?)
> **Answer**: "Sir, bina Docker ke project run karne ke liye har new PC par Python 3, Node.js, npm packages, aur Django dependencies manually install karni padti thi, jisse 'It works on my machine but not on yours' wali problem aati thi. 
> Docker containerization ke sath pura project isolated environment me package ho jata hai. Kisi bhi examiner ya team member ke laptop par sirf ek command `docker compose up --build` se pura project (Frontend, Backend, aur Database) 2 minute me live ho jata hai."

### Q2: Aapne kitne containers banaye hain? (Multi-container Architecture)
> **Answer**: "Humne **Docker Compose** ka use karke **2 separate services** banayi hain:
> 1. **Backend Container**: Python 3.12-slim base image par Django REST Framework chalta hai. Isme health-check aur entrypoint script hai jo database automatically migrate aur seed karti hai.
> 2. **Frontend Container**: Multi-stage build use kiya gaya hai. Pehle stage me Node 20 par React Vite app build hota hai, aur final stage me super-fast **Nginx Alpine** server static files serve karta hai aur `/api` requests backend ko proxy karta hai."

### Q3: Container band hone par database data delete hota hai ya safe rehta hai? (Data Persistence)
> **Answer**: "Data 100% safe rehta hai sir. Humne `docker-compose.yml` me **Docker Volume Binding** use ki hai:
> `./backend/db.sqlite3:/app/db.sqlite3`
> Container ke andar ki database host machine ki actual `db.sqlite3` file ke sath synced rehti hai, isliye container restart ya delete hone par bhi koi data loss nahi hota."

### Q4: Multi-stage build ka kya benefit hai?
> **Answer**: "Multi-stage build se final image size bohot chota ho jata hai aur production me Node.js ka heavy footprint nahi rehta. Sirf lightweight Nginx server (~25MB) production me run hota hai, jisse security aur speed dono improve hoti hain."
