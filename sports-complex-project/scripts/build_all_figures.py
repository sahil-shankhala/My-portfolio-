import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

os.makedirs('docs/diagrams', exist_ok=True)

def generate_all():
    print("[*] Generating all presentation diagrams and figures...")

    # 1. DFD Level 1 - User Module
    fig, ax = plt.subplots(figsize=(12, 8), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 12); ax.set_ylim(0, 8)
    box_p = dict(boxstyle="circle,pad=0.5", fc="#eff6ff", ec="#2563eb", lw=2)
    box_e = dict(boxstyle="square,pad=0.5", fc="#f1f5f9", ec="#334155", lw=2)
    box_d = dict(boxstyle="round,pad=0.4", fc="#fef3c7", ec="#d97706", lw=1.5)

    ax.text(1.5, 4.0, "ATHLETE / USER\n(Student Player)", ha="center", va="center", bbox=box_e, fontsize=10, weight="bold")
    procs = [
        (4.5, 6.8, "1.0\nRegistration &\nJWT Login"),
        (4.5, 5.2, "2.0\nLive Scoreboard\n& Commentary"),
        (4.5, 3.6, "3.0\nGround Booking\n& Schedule"),
        (4.5, 2.0, "4.0\nEquipment\nIssue Request"),
        (4.5, 0.6, "5.0\nE-Certificate\n& QR Pass"),
    ]
    for x, y, label in procs:
        ax.text(x, y, label, ha="center", va="center", bbox=box_p, fontsize=8.5, weight="bold")
        ax.annotate("", xy=(x-0.7, y), xytext=(2.4, 4.0), arrowprops=dict(arrowstyle="<->", color="#2563eb", lw=1.2))

    stores = [
        (9.5, 6.8, "D1: Users & Profiles"),
        (9.5, 5.2, "D2: Matches & Scores"),
        (9.5, 3.6, "D3: Facility Bookings"),
        (9.5, 2.0, "D4: Equipment & Issues"),
        (9.5, 0.6, "D5: Certificates DB"),
    ]
    for i, (x, y, label) in enumerate(stores):
        ax.text(x, y, label, ha="center", va="center", bbox=box_d, fontsize=8.5, weight="bold")
        px, py, _ = procs[i]
        ax.annotate("", xy=(x-1.5, y), xytext=(px+0.8, py), arrowprops=dict(arrowstyle="<->", color="#d97706", lw=1.2))

    plt.title("DFD Level 1 (Athlete & Coach Module) — Sports Complex Management System", fontsize=13, weight="bold", pad=15)
    plt.tight_layout()
    plt.savefig('docs/diagrams/dfd_level_1_user.png', bbox_inches='tight')
    plt.close()

    # 2. DFD Level 1 - Admin & Org Module
    fig, ax = plt.subplots(figsize=(12, 8), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 12); ax.set_ylim(0, 8)
    box_admin = dict(boxstyle="square,pad=0.5", fc="#fdf2f8", ec="#db2777", lw=2)
    ax.text(1.5, 4.0, "ADMIN & ORG\n(Sports Officer)", ha="center", va="center", bbox=box_admin, fontsize=10, weight="bold")

    admin_procs = [
        (4.8, 6.8, "1.0\nCharter Teams &\nAppoint Coaches"),
        (4.8, 5.2, "2.0\nTournament &\nFixture Scheduling"),
        (4.8, 3.6, "3.0\nApprove Ground\nSlots & Venues"),
        (4.8, 2.0, "4.0\nInventory Control &\nGear Issuance"),
        (4.8, 0.6, "5.0\nIssue Verifiable\nCertificates & Passes"),
    ]
    for x, y, label in admin_procs:
        ax.text(x, y, label, ha="center", va="center", bbox=box_p, fontsize=8.5, weight="bold")
        ax.annotate("", xy=(x-0.8, y), xytext=(2.4, 4.0), arrowprops=dict(arrowstyle="<->", color="#db2777", lw=1.2))

    admin_stores = [
        (9.5, 6.8, "D6: Teams & Rosters"),
        (9.5, 5.2, "D7: Tournaments & Fixtures"),
        (9.5, 3.6, "D3: Ground Bookings"),
        (9.5, 2.0, "D4: Equipment Inventory"),
        (9.5, 0.6, "D5: Certificates & QR"),
    ]
    for i, (x, y, label) in enumerate(admin_stores):
        ax.text(x, y, label, ha="center", va="center", bbox=box_d, fontsize=8.5, weight="bold")
        px, py, _ = admin_procs[i]
        ax.annotate("", xy=(x-1.5, y), xytext=(px+0.9, py), arrowprops=dict(arrowstyle="<->", color="#d97706", lw=1.2))

    plt.title("DFD Level 1 (Admin & Organization Module) — Sports Complex Management System", fontsize=13, weight="bold", pad=15)
    plt.tight_layout()
    plt.savefig('docs/diagrams/dfd_level_1_admin.png', bbox_inches='tight')
    plt.close()

    # 3. DFD Level 2 - Detailed Functional Decomposition
    fig, ax = plt.subplots(figsize=(12, 7.5), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 12); ax.set_ylim(0, 7.5)
    ax.text(1.5, 3.8, "COACH / TRAINER\n(Field Officer)", ha="center", va="center", bbox=box_e, fontsize=10, weight="bold")

    sub_procs = [
        (4.6, 6.2, "2.1 Mark Daily Match\nAttendance (Round Figure)"),
        (4.6, 4.6, "2.2 Record Player Physical\n& Biometric Test Reports"),
        (4.6, 3.0, "2.3 Update Live Scorepad\n& Ball-by-Ball Feed"),
        (4.6, 1.4, "2.4 Select Squad Members\n& Set Specialities"),
    ]
    for x, y, label in sub_procs:
        ax.text(x, y, label, ha="center", va="center", bbox=box_p, fontsize=8.5, weight="bold")
        ax.annotate("", xy=(x-1.1, y), xytext=(2.4, 3.8), arrowprops=dict(arrowstyle="<->", color="#10b981", lw=1.2))

    sub_stores = [
        (9.5, 6.2, "D8: Attendance Logs"),
        (9.5, 4.6, "D9: Player Test Reports"),
        (9.5, 3.0, "D2: Match Live State"),
        (9.5, 1.4, "D6: Team Squad List"),
    ]
    for i, (x, y, label) in enumerate(sub_stores):
        ax.text(x, y, label, ha="center", va="center", bbox=box_d, fontsize=8.5, weight="bold")
        px, py, _ = sub_procs[i]
        ax.annotate("", xy=(x-1.5, y), xytext=(px+1.2, py), arrowprops=dict(arrowstyle="<->", color="#d97706", lw=1.2))

    plt.title("DFD Level 2 (Coach Operations & Live Match Portal Decomposition)", fontsize=13, weight="bold", pad=15)
    plt.tight_layout()
    plt.savefig('docs/diagrams/dfd_level_2.png', bbox_inches='tight')
    plt.close()

    # 4. State Chart Diagram
    fig, ax = plt.subplots(figsize=(11, 6), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 11); ax.set_ylim(0, 6)
    box_state = dict(boxstyle="round4,pad=0.5", fc="#eff6ff", ec="#2563eb", lw=2)

    states = [
        (1.5, 3.0, "FIXTURE\nSCHEDULED\n[Upcoming]"),
        (4.5, 4.5, "TOSS &\nWARMUP\n[Drills Active]"),
        (4.5, 1.5, "GROUND\nRESERVED\n[Slot Pending]"),
        (7.5, 4.5, "MATCH LIVE\nIN PROGRESS\n[Ball-by-Ball]"),
        (7.5, 1.5, "BOOKING\nAPPROVED\n[Pass Generated]"),
        (10.0, 3.0, "COMPLETED\n& ARCHIVED\n[Cert Issued]"),
    ]
    for x, y, label in states:
        ax.text(x, y, label, ha="center", va="center", bbox=box_state, fontsize=8.5, weight="bold")

    ax.annotate("Toss Held", xy=(3.6, 4.3), xytext=(2.2, 3.4), arrowprops=dict(arrowstyle="->", color="#2563eb", lw=1.5))
    ax.annotate("Slot Requested", xy=(3.6, 1.7), xytext=(2.2, 2.7), arrowprops=dict(arrowstyle="->", color="#2563eb", lw=1.5))
    ax.annotate("Match Starts", xy=(6.6, 4.5), xytext=(5.4, 4.5), arrowprops=dict(arrowstyle="->", color="#10b981", lw=1.5))
    ax.annotate("Admin Confirms", xy=(6.6, 1.5), xytext=(5.4, 1.5), arrowprops=dict(arrowstyle="->", color="#10b981", lw=1.5))
    ax.annotate("Final Whistle", xy=(9.2, 3.4), xytext=(8.4, 4.3), arrowprops=dict(arrowstyle="->", color="#ef4444", lw=1.5))
    ax.annotate("Event Finished", xy=(9.2, 2.7), xytext=(8.4, 1.7), arrowprops=dict(arrowstyle="->", color="#ef4444", lw=1.5))

    plt.title("State Chart Diagram — Match Progression & Facility Booking Lifecycle", fontsize=13, weight="bold", pad=15)
    plt.tight_layout()
    plt.savefig('docs/diagrams/state_chart_diagram.png', bbox_inches='tight')
    plt.close()

    # 5. Sequence Diagram
    fig, ax = plt.subplots(figsize=(11, 7), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 11); ax.set_ylim(0, 7)
    lifelines = [(1.5, "Athlete / User"), (4.2, "React 19 Frontend"), (7.0, "Django REST API"), (9.8, "Database (SQLite)")]
    for x, label in lifelines:
        ax.text(x, 6.4, label, ha="center", va="center", bbox=dict(boxstyle="round,pad=0.4", fc="#e0e7ff", ec="#4338ca", lw=1.5), fontsize=9, weight="bold")
        ax.plot([x, x], [0.8, 6.0], linestyle="--", color="#94a3b8", lw=1.2)

    msgs = [
        (1.5, 4.2, 5.4, "1. Select Team & Request Facility Slot", "#2563eb", False),
        (4.2, 7.0, 4.8, "2. POST /api/bookings/ (JWT Bearer)", "#2563eb", False),
        (7.0, 9.8, 4.2, "3. INSERT INTO api_facilitybooking", "#059669", False),
        (9.8, 7.0, 3.6, "4. Record Saved (ID: 104, Status: PENDING)", "#059669", True),
        (7.0, 4.2, 3.0, "5. HTTP 201 Created (JSON Response)", "#2563eb", True),
        (4.2, 1.5, 2.4, "6. Render Instant Confirmation Toast & Pass", "#2563eb", True),
        (4.2, 7.0, 1.6, "7. GET /api/matches/ (Live Score Stream)", "#d97706", False),
        (7.0, 4.2, 1.0, "8. Real-Time Scores & Commentary Delivered", "#d97706", True),
    ]
    for x1, x2, y, txt, col, dashed in msgs:
        ls = "--" if dashed else "-"
        ax.annotate("", xy=(x2, y), xytext=(x1, y), arrowprops=dict(arrowstyle="->", color=col, lw=1.4, linestyle=ls))
        ax.text((x1 + x2)/2, y + 0.15, txt, ha="center", va="bottom", fontsize=8, color="#1e293b", weight="semibold")

    plt.title("Sequence Diagram — Athlete Facility Reservation & Real-Time Score Tracking", fontsize=13, weight="bold", pad=15)
    plt.tight_layout()
    plt.savefig('docs/diagrams/sequence_diagram.png', bbox_inches='tight')
    plt.close()

    # 6. UI Figures: Teams & Squad Management
    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 10); ax.set_ylim(0, 6)
    frame = patches.FancyBboxPatch((0.2, 0.2), 9.6, 5.6, boxstyle="round,pad=0.2", fc="#0f172a", ec="#334155", lw=2)
    ax.add_patch(frame)
    ax.text(0.6, 5.3, "● ● ●  Sports Complex Portal — TEAMS VIEW & SQUAD ROSTER MANAGEMENT", color="#94a3b8", fontsize=10, weight="bold")
    ax.plot([0.2, 9.8], [5.0, 5.0], color="#1e293b", lw=1.5)

    card1 = patches.FancyBboxPatch((0.6, 1.2), 4.2, 3.5, boxstyle="round,pad=0.3", fc="#1e293b", ec="#3b82f6", lw=1.5)
    ax.add_patch(card1)
    ax.text(0.9, 4.3, "🛡️ GUJARAT TITANS SQUAD", color="#ffffff", fontsize=11, weight="bold")
    ax.text(0.9, 3.9, "⚽ Cricket | Organization: Gujarat State Athletics", color="#60a5fa", fontsize=8.5)
    ax.text(0.9, 3.5, "Appointed Coach: 📋 Coach Rahul Sharma", color="#10b981", fontsize=8.5, weight="bold")
    ax.text(0.9, 3.1, "Active Squad Members (14 Players Assigned):", color="#e2e8f0", fontsize=8.5, weight="bold")
    ax.text(0.9, 2.7, "• Sahil Patel (#10 - Wicket Keeper & Batsman)", color="#cbd5e1", fontsize=8)
    ax.text(0.9, 2.3, "• Rohit Verma (#07 - Fast Bowler)", color="#cbd5e1", fontsize=8)
    ax.text(0.9, 1.9, "• Priya Singh (#18 - All-Rounder)", color="#cbd5e1", fontsize=8)
    ax.text(0.9, 1.4, "[✏️ Edit Team Details]   [👥 Manage Squad]", color="#38bdf8", fontsize=8.5, weight="bold")

    card2 = patches.FancyBboxPatch((5.2, 1.2), 4.2, 3.5, boxstyle="round,pad=0.3", fc="#1e293b", ec="#10b981", lw=1.5)
    ax.add_patch(card2)
    ax.text(5.5, 4.3, "🛡️ CAMPUS KINGS FC", color="#ffffff", fontsize=11, weight="bold")
    ax.text(5.5, 3.9, "⚽ Football | Organization: Titans Sports Club", color="#34d399", fontsize=8.5)
    ax.text(5.5, 3.5, "Appointed Coach: 📋 Coach Amit Deshmukh", color="#10b981", fontsize=8.5, weight="bold")
    ax.text(5.5, 3.1, "Active Squad Members (11 Players Assigned):", color="#e2e8f0", fontsize=8.5, weight="bold")
    ax.text(5.5, 2.7, "• David Miller (#09 - Center Striker)", color="#cbd5e1", fontsize=8)
    ax.text(5.5, 2.3, "• Karan Mehta (#01 - Goalkeeper)", color="#cbd5e1", fontsize=8)
    ax.text(5.5, 1.9, "• Hardik Rathod (#04 - Defender)", color="#cbd5e1", fontsize=8)
    ax.text(5.5, 1.4, "[✏️ Edit Team Details]   [👥 Manage Squad]", color="#34d399", fontsize=8.5, weight="bold")

    plt.tight_layout()
    plt.savefig('docs/diagrams/fig_teams_squad.png', bbox_inches='tight')
    plt.close()

    # 7. UI Figures: Coach Management & Team Appointment
    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 10); ax.set_ylim(0, 6)
    frame = patches.FancyBboxPatch((0.2, 0.2), 9.6, 5.6, boxstyle="round,pad=0.2", fc="#f8fafc", ec="#cbd5e1", lw=2)
    ax.add_patch(frame)
    ax.text(0.6, 5.3, "● ● ●  Sports Complex Portal — COACH DIRECTORY & SQUAD APPOINTMENT", color="#475569", fontsize=10, weight="bold")
    ax.plot([0.2, 9.8], [5.0, 5.0], color="#e2e8f0", lw=1.5)

    cbox1 = patches.FancyBboxPatch((0.6, 1.0), 8.8, 3.7, boxstyle="round,pad=0.3", fc="#ffffff", ec="#10b981", lw=2)
    ax.add_patch(cbox1)
    ax.text(0.9, 4.3, "📋 Head Coach: Rahul Sharma  |  Certified Senior Tactical Trainer", color="#0f172a", fontsize=11, weight="bold")
    ax.text(0.9, 3.9, "Experience: 8 Years  •  Teams Led: 5  •  Titles Won: 4  •  Win Ratio: 82.5%", color="#059669", fontsize=9, weight="bold")
    ax.text(0.9, 3.4, "Currently Assigned Teams (Live Badges):", color="#334155", fontsize=9, weight="bold")
    ax.text(0.9, 2.9, "  [🛡️ Gujarat Titans ✕]    [🛡️ Ahmedabad Royals ✕]", color="#2563eb", fontsize=9, weight="bold")
    ax.text(0.9, 2.3, "1-Click Squad Assignment: [Select Team to Assign ▼]  -> Updates Database Immediately!", color="#475569", fontsize=8.5)
    ax.text(0.9, 1.7, "Specialization Focus: Fast Bowling Analysis, Match Day Field Tactics & Conditioning", color="#64748b", fontsize=8.5)
    ax.text(0.9, 1.2, "Student Reviews: ⭐⭐⭐⭐⭐ 4.9/5.0 ('Excellent match strategy and disciplined drills')", color="#d97706", fontsize=8.5)

    plt.tight_layout()
    plt.savefig('docs/diagrams/fig_coaches.png', bbox_inches='tight')
    plt.close()

    # 8. UI Figures: Round-Figure Match Attendance
    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 10); ax.set_ylim(0, 6)
    frame = patches.FancyBboxPatch((0.2, 0.2), 9.6, 5.6, boxstyle="round,pad=0.2", fc="#ffffff", ec="#cbd5e1", lw=2)
    ax.add_patch(frame)
    ax.text(0.6, 5.3, "● ● ●  Sports Complex Portal — ROUND-FIGURE MATCH ATTENDANCE SHEET", color="#475569", fontsize=10, weight="bold")
    ax.plot([0.2, 9.8], [5.0, 5.0], color="#e2e8f0", lw=1.5)

    tbox = patches.FancyBboxPatch((0.6, 0.8), 8.8, 3.9, boxstyle="round,pad=0.3", fc="#f8fafc", ec="#e2e8f0", lw=1.5)
    ax.add_patch(tbox)
    ax.text(0.9, 4.3, "SESSION: GTU Inter-College Match 04  |  Target: Round Figure Baseline (10 Matches)", color="#1e3a8a", fontsize=10, weight="bold")
    ax.text(0.9, 3.8, "Athlete Name          Scheduled   Matches Played   Drills Attended   Selection Status", color="#64748b", fontsize=8.5, weight="bold")
    ax.plot([0.9, 9.1], [3.6, 3.6], color="#cbd5e1", lw=1)
    ax.text(0.9, 3.2, "Sahil Patel (#10)        10          8 Matches        12 Drills       [SELECTED ✓]", color="#0f172a", fontsize=8.5)
    ax.text(0.9, 2.7, "Rohit Verma (#07)        10          9 Matches        14 Drills       [SELECTED ✓]", color="#0f172a", fontsize=8.5)
    ax.text(0.9, 2.2, "Priya Singh (#18)        10         10 Matches        15 Drills       [SELECTED ✓]", color="#0f172a", fontsize=8.5)
    ax.text(0.9, 1.7, "Amitabh Kumar (#03)      10          2 Matches         4 Drills       [BENCHMARK ⚠️]", color="#ef4444", fontsize=8.5)
    ax.text(0.9, 1.1, "Note: Attendance is computed in integer round figures based strictly on matches played on field.", color="#059669", fontsize=8, style="italic")

    plt.tight_layout()
    plt.savefig('docs/diagrams/fig_attendance.png', bbox_inches='tight')
    plt.close()

    # 9. UI Figures: Ground Bookings
    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 10); ax.set_ylim(0, 6)
    frame = patches.FancyBboxPatch((0.2, 0.2), 9.6, 5.6, boxstyle="round,pad=0.2", fc="#0f172a", ec="#334155", lw=2)
    ax.add_patch(frame)
    ax.text(0.6, 5.3, "● ● ●  Sports Complex Portal — FACILITIES & GROUND RESERVATIONS", color="#94a3b8", fontsize=10, weight="bold")
    ax.plot([0.2, 9.8], [5.0, 5.0], color="#1e293b", lw=1.5)

    gbox1 = patches.FancyBboxPatch((0.6, 1.0), 4.2, 3.7, boxstyle="round,pad=0.3", fc="#1e293b", ec="#8b5cf6", lw=1.5)
    ax.add_patch(gbox1)
    ax.text(0.9, 4.3, "🏟️ MAIN SYNTHETIC TURF", color="#ffffff", fontsize=11, weight="bold")
    ax.text(0.9, 3.9, "Floodlit Football & Athletics Arena (105m x 68m)", color="#c4b5fd", fontsize=8.5)
    ax.text(0.9, 3.3, "Slot: 04:00 PM - 06:00 PM", color="#a7f3d0", fontsize=9, weight="bold")
    ax.text(0.9, 2.8, "Reserved By: Gujarat State Titans", color="#e2e8f0", fontsize=8.5)
    ax.text(0.9, 2.3, "Purpose: Inter-College Semi-Final Practice", color="#94a3b8", fontsize=8.5)
    ax.text(0.9, 1.5, "STATUS: [APPROVED ✓]  Pass ID: #GTU-ST-402", color="#10b981", fontsize=9, weight="bold")

    gbox2 = patches.FancyBboxPatch((5.2, 1.0), 4.2, 3.7, boxstyle="round,pad=0.3", fc="#1e293b", ec="#3b82f6", lw=1.5)
    ax.add_patch(gbox2)
    ax.text(5.5, 4.3, "🏏 UNIVERSITY CRICKET OVAL", color="#ffffff", fontsize=11, weight="bold")
    ax.text(5.5, 3.9, "Natural Grass Pitch with Pavilion (75-yard boundary)", color="#93c5fd", fontsize=8.5)
    ax.text(5.5, 3.3, "Slot: 08:00 AM - 12:00 PM", color="#fde047", fontsize=9, weight="bold")
    ax.text(5.5, 2.8, "Reserved By: Campus Kings Sports Club", color="#e2e8f0", fontsize=8.5)
    ax.text(5.5, 2.3, "Purpose: GTU Inter-College Championship Day 2", color="#94a3b8", fontsize=8.5)
    ax.text(5.5, 1.5, "STATUS: [CONFIRMED ✓]  Pass ID: #GTU-CO-109", color="#3b82f6", fontsize=9, weight="bold")

    plt.tight_layout()
    plt.savefig('docs/diagrams/fig_facilities.png', bbox_inches='tight')
    plt.close()

    # 10. UI Figures: Equipment Inventory
    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 10); ax.set_ylim(0, 6)
    frame = patches.FancyBboxPatch((0.2, 0.2), 9.6, 5.6, boxstyle="round,pad=0.2", fc="#f8fafc", ec="#cbd5e1", lw=2)
    ax.add_patch(frame)
    ax.text(0.6, 5.3, "● ● ●  Sports Complex Portal — EQUIPMENT INVENTORY & GEAR ISSUANCE", color="#475569", fontsize=10, weight="bold")
    ax.plot([0.2, 9.8], [5.0, 5.0], color="#e2e8f0", lw=1.5)

    eq_items = [
        (0.6, 2.7, 4.2, 2.0, "🏏 SG English Willow Cricket Kit", "Total: 10 | Available: 8 | Issued: 2", "In Stock (80%)", "#eff6ff", "#1d4ed8"),
        (5.2, 2.7, 4.2, 2.0, "⚽ FIFA Match Footballs (Size 5)", "Total: 25 | Available: 22 | Issued: 3", "In Stock (88%)", "#f0fdf4", "#15803d"),
        (0.6, 0.5, 4.2, 1.9, "🏸 Yonex Nanoray Badminton Racquets", "Total: 20 | Available: 18 | Issued: 2", "In Stock (90%)", "#faf5ff", "#7e22ce"),
        (5.2, 0.5, 4.2, 1.9, "🏀 Spalding Pro Basketballs", "Total: 15 | Available: 12 | Issued: 3", "In Stock (80%)", "#fffbeb", "#b45309"),
    ]
    for x, y, w, h, title, sub, st, bg, col in eq_items:
        card = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.2", fc=bg, ec=col, lw=1.5)
        ax.add_patch(card)
        ax.text(x + 0.3, y + h - 0.5, title, color="#0f172a", fontsize=9.5, weight="bold")
        ax.text(x + 0.3, y + h - 1.0, sub, color="#475569", fontsize=8.5)
        ax.text(x + 0.3, y + 0.4, f"Status: {st}", color=col, fontsize=8.5, weight="bold")

    plt.tight_layout()
    plt.savefig('docs/diagrams/fig_equipment.png', bbox_inches='tight')
    plt.close()

    # 11. UI Figures: Mobile App & Responsive QR Section
    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 10); ax.set_ylim(0, 6)
    frame = patches.FancyBboxPatch((0.2, 0.2), 9.6, 5.6, boxstyle="round,pad=0.2", fc="#0f172a", ec="#334155", lw=2)
    ax.add_patch(frame)
    ax.text(0.6, 5.3, "● ● ●  Sports Complex Portal — MOBILE RESPONSIVE UI & INSTANT PHONE QR SCANNER", color="#94a3b8", fontsize=10, weight="bold")
    ax.plot([0.2, 9.8], [5.0, 5.0], color="#1e293b", lw=1.5)

    qr_box = patches.FancyBboxPatch((0.6, 0.8), 8.8, 3.9, boxstyle="round,pad=0.3", fc="#1e293b", ec="#38bdf8", lw=2)
    ax.add_patch(qr_box)
    ax.text(0.9, 4.3, "📱 MOBILE RESPONSIVE DESIGN & ON-DEVICE PORTABILITY", color="#ffffff", fontsize=11, weight="bold")
    ax.text(0.9, 3.8, "• Touch-First Navigation Strip: Swipe horizontally across all match tabs without cramped arrows", color="#94a3b8", fontsize=8.5)
    ax.text(0.9, 3.3, "• Single-Column Auto Collapsing: Modals, forms & team grids scale smoothly for screens < 480px", color="#94a3b8", fontsize=8.5)
    ax.text(0.9, 2.8, "• Native LAN QR Code: Smartphone camera scan instantly launches web app at http://192.168.1.87:5173", color="#a7f3d0", fontsize=8.5, weight="bold")
    ax.text(0.9, 2.2, "• Responsive Data Tables: Touch scrollable sheets prevent any awkward horizontal page breakage", color="#94a3b8", fontsize=8.5)
    ax.text(0.9, 1.4, "[📱 Test on Smartphone]   [⚡ PWA Ready]   [✨ Fast Touch UI]", color="#38bdf8", fontsize=9, weight="bold")

    plt.tight_layout()
    plt.savefig('docs/diagrams/fig_mobile_responsive.png', bbox_inches='tight')
    plt.close()

    # 12. UI Figures: Docker Multi-Container Architecture
    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 10); ax.set_ylim(0, 6)
    frame = patches.FancyBboxPatch((0.2, 0.2), 9.6, 5.6, boxstyle="round,pad=0.2", fc="#090d16", ec="#1e293b", lw=2)
    ax.add_patch(frame)
    ax.text(0.6, 5.3, "● ● ●  Sports Complex Portal — DOCKER MULTI-CONTAINER ARCHITECTURE", color="#38bdf8", fontsize=10, weight="bold")
    ax.plot([0.2, 9.8], [5.0, 5.0], color="#1e293b", lw=1.5)

    c_fe = patches.FancyBboxPatch((0.6, 1.2), 4.1, 3.4, boxstyle="round,pad=0.3", fc="#0f172a", ec="#3b82f6", lw=2)
    ax.add_patch(c_fe)
    ax.text(0.9, 4.2, "🐳 FRONTEND CONTAINER", color="#60a5fa", fontsize=10.5, weight="bold")
    ax.text(0.9, 3.8, "Service: sports_complex_frontend", color="#cbd5e1", fontsize=8)
    ax.text(0.9, 3.4, "Base: Nginx Alpine (Multi-stage)", color="#94a3b8", fontsize=8)
    ax.text(0.9, 3.0, "Port: 0.0.0.0:5173 -> 5173", color="#34d399", fontsize=8.5, weight="bold")
    ax.text(0.9, 2.5, "Features:", color="#e2e8f0", fontsize=8, weight="bold")
    ax.text(0.9, 2.1, "• Serves Minified React 19 SPA", color="#cbd5e1", fontsize=8)
    ax.text(0.9, 1.7, "• Reverse Proxies /api/ calls", color="#cbd5e1", fontsize=8)
    ax.text(0.9, 1.3, "STATUS: Up & Healthy ✓", color="#10b981", fontsize=8.5, weight="bold")

    c_be = patches.FancyBboxPatch((5.3, 1.2), 4.1, 3.4, boxstyle="round,pad=0.3", fc="#0f172a", ec="#10b981", lw=2)
    ax.add_patch(c_be)
    ax.text(5.6, 4.2, "🐳 BACKEND CONTAINER", color="#34d399", fontsize=10.5, weight="bold")
    ax.text(5.6, 3.8, "Service: sports_complex_backend", color="#cbd5e1", fontsize=8)
    ax.text(5.6, 3.4, "Base: Python 3.12-slim", color="#94a3b8", fontsize=8)
    ax.text(5.6, 3.0, "Port: 0.0.0.0:8000 -> 8000", color="#34d399", fontsize=8.5, weight="bold")
    ax.text(5.6, 2.5, "Features:", color="#e2e8f0", fontsize=8, weight="bold")
    ax.text(5.6, 2.1, "• Django REST API + SimpleJWT", color="#cbd5e1", fontsize=8)
    ax.text(5.6, 1.7, "• Auto-migrates & seeds demo DB", color="#cbd5e1", fontsize=8)
    ax.text(5.6, 1.3, "STATUS: Up & Healthy ✓", color="#10b981", fontsize=8.5, weight="bold")

    plt.tight_layout()
    plt.savefig('docs/diagrams/fig_docker_arch.png', bbox_inches='tight')
    plt.close()

    # 13. UI Figures: Multi-Role Registration & Login
    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 10); ax.set_ylim(0, 6)
    frame = patches.FancyBboxPatch((0.2, 0.2), 9.6, 5.6, boxstyle="round,pad=0.2", fc="#ffffff", ec="#cbd5e1", lw=2)
    ax.add_patch(frame)
    ax.text(0.6, 5.3, "● ● ●  Sports Complex Portal — MULTI-ROLE REGISTRATION & AUTHENTICATION", color="#475569", fontsize=10, weight="bold")
    ax.plot([0.2, 9.8], [5.0, 5.0], color="#e2e8f0", lw=1.5)

    lbox = patches.FancyBboxPatch((0.6, 0.8), 8.8, 3.9, boxstyle="round,pad=0.3", fc="#f8fafc", ec="#cbd5e1", lw=1.5)
    ax.add_patch(lbox)
    ax.text(0.9, 4.3, "ROLE SELECTION & ACCESS SECURITY (JWT TOKEN VALIDATION)", color="#1e3a8a", fontsize=10.5, weight="bold")
    ax.text(0.9, 3.8, "Public Self-Registration Roles Supported:", color="#334155", fontsize=9, weight="bold")
    ax.text(0.9, 3.3, "  [Athlete / Player]      [Coach (with Specialization)]      [Organization (with Team & Sport)]", color="#2563eb", fontsize=8.5, weight="bold")
    ax.text(0.9, 2.6, "Secure Authentication Credentials:", color="#475569", fontsize=9, weight="bold")
    ax.text(0.9, 2.1, "  * Verified Username & Password Authentication with PBKDF2 Password Hashing", color="#059669", fontsize=8.5)
    ax.text(0.9, 1.6, "  * Role-Based Access Routing: Admin, Coach, Player, Organization Dashboards", color="#d97706", fontsize=8.5)
    ax.text(0.9, 1.0, "Security Guard: Admin role self-registration is strictly blocked (HTTP 400). Only Super Admin charters Admins.", color="#dc2626", fontsize=8, style="italic")

    plt.tight_layout()
    plt.savefig('docs/diagrams/fig_login_roles.png', bbox_inches='tight')
    plt.close()

    print("[SUCCESS] All 13 diagrams and figures generated successfully!")

if __name__ == '__main__':
    generate_all()
