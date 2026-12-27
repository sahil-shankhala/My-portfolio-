import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

os.makedirs('docs/diagrams', exist_ok=True)

def create_flowchart():
    fig, ax = plt.subplots(figsize=(10, 14), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 14)

    box_blue = dict(boxstyle="round,pad=0.5", fc="#eff6ff", ec="#2563eb", lw=2)
    box_green = dict(boxstyle="round,pad=0.5", fc="#ecfdf5", ec="#059669", lw=2)
    box_amber = dict(boxstyle="round4,pad=0.5", fc="#fffbeb", ec="#d97706", lw=2)
    box_purple = dict(boxstyle="round,pad=0.5", fc="#faf5ff", ec="#9333ea", lw=2)
    box_gray = dict(boxstyle="round,pad=0.5", fc="#f8fafc", ec="#475569", lw=2)

    ax.text(5, 13.2, "START / User Opens Application\n(Web Portal or React Native Mobile App)", ha="center", va="center", bbox=box_blue, fontsize=10, weight="bold")
    ax.annotate("", xy=(5, 12.3), xytext=(5, 12.8), arrowprops=dict(arrowstyle="->", lw=1.5, color="#1e293b"))

    ax.text(5, 12.0, "Role Selection & Authentication\n(JWT Token Validation)", ha="center", va="center", bbox=box_amber, fontsize=9.5, weight="bold")
    ax.annotate("", xy=(2.2, 10.8), xytext=(4.0, 11.6), arrowprops=dict(arrowstyle="->", lw=1.5, color="#1e293b"))
    ax.annotate("", xy=(5.0, 10.8), xytext=(5.0, 11.4), arrowprops=dict(arrowstyle="->", lw=1.5, color="#1e293b"))
    ax.annotate("", xy=(7.8, 10.8), xytext=(6.0, 11.6), arrowprops=dict(arrowstyle="->", lw=1.5, color="#1e293b"))

    ax.text(2.2, 10.2, "ADMIN / SPORTS OFFICER\n• Register Candidate / Athlete\n• Manage Tournaments & Grounds\n• Issue Equipment & Approve Slots\n• Generate Digital Certificates", ha="center", va="center", bbox=box_green, fontsize=8.5)
    ax.text(5.0, 10.2, "COACH / TRAINER\n• Mark Daily Attendance\n• Update Player Fitness Metrics\n• Submit Match Strategy & Team\n• Track Squad Performance", ha="center", va="center", bbox=box_purple, fontsize=8.5)
    ax.text(7.8, 10.2, "PLAYER / ATHLETE\n• View Live Match Scoreboard\n• Request Facility / Ground Slot\n• Request Sports Gear / Kit\n• Download Verified Certificate", ha="center", va="center", bbox=box_blue, fontsize=8.5)

    ax.annotate("", xy=(5, 8.5), xytext=(2.2, 9.2), arrowprops=dict(arrowstyle="->", lw=1.5, color="#1e293b"))
    ax.annotate("", xy=(5, 8.5), xytext=(5.0, 9.2), arrowprops=dict(arrowstyle="->", lw=1.5, color="#1e293b"))
    ax.annotate("", xy=(5, 8.5), xytext=(7.8, 9.2), arrowprops=dict(arrowstyle="->", lw=1.5, color="#1e293b"))

    ax.text(5, 8.0, "DJANGO REST FRAMEWORK BACKEND ENGINE\n(REST API Endpoints + SimpleJWT Auth Guards)", ha="center", va="center", bbox=box_amber, fontsize=10, weight="bold")
    ax.annotate("", xy=(5, 6.9), xytext=(5, 7.4), arrowprops=dict(arrowstyle="->", lw=1.5, color="#1e293b"))

    ax.text(5, 6.4, "CENTRAL RELATIONAL DATABASE (SQLite / PostgreSQL)\n[Users | Sports | Teams | Players | Matches | Attendance | Bookings | Equipment | Certificates | Feedback]", ha="center", va="center", bbox=box_gray, fontsize=9, weight="bold")
    ax.annotate("", xy=(5, 5.3), xytext=(5, 5.8), arrowprops=dict(arrowstyle="->", lw=1.5, color="#1e293b"))

    ax.text(5, 4.8, "Live Scoreboard & Ball-by-Ball Match Engine\n(Real-Time Updates, Commentary & Run-rate)", ha="center", va="center", bbox=box_blue, fontsize=9.5)
    ax.annotate("", xy=(5, 3.7), xytext=(5, 4.2), arrowprops=dict(arrowstyle="->", lw=1.5, color="#1e293b"))

    ax.text(5, 3.2, "Digital Certificate & Gate Pass Generation\n(Unique UUID Verification & QR Code Verification)", ha="center", va="center", bbox=box_green, fontsize=9.5)
    ax.annotate("", xy=(5, 2.1), xytext=(5, 2.6), arrowprops=dict(arrowstyle="->", lw=1.5, color="#1e293b"))

    ax.text(5, 1.5, "Inquiries, Grievance Resolution & Broadcast Alerts\n(Athlete Support & Campus Notifications)", ha="center", va="center", bbox=box_purple, fontsize=9.5)
    ax.annotate("", xy=(5, 0.6), xytext=(5, 1.0), arrowprops=dict(arrowstyle="->", lw=1.5, color="#1e293b"))

    ax.text(5, 0.3, "END / Session Logged Out", ha="center", va="center", bbox=box_blue, fontsize=10, weight="bold")

    plt.title("System Flowchart — Sports Complex Management System", fontsize=13, weight="bold", pad=15)
    plt.tight_layout()
    plt.savefig('docs/diagrams/flowchart.png', bbox_inches='tight')
    plt.close()

def create_dfd_level_0():
    fig, ax = plt.subplots(figsize=(11, 7), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 7)

    box_entity = dict(boxstyle="square,pad=0.6", fc="#f1f5f9", ec="#334155", lw=2)
    box_proc = dict(boxstyle="circle,pad=0.8", fc="#eff6ff", ec="#2563eb", lw=2.5)
    box_store = dict(boxstyle="round,pad=0.5", fc="#fef3c7", ec="#d97706", lw=2)

    ax.text(1.5, 5.2, "USER / ATHLETE\n(Player)", ha="center", va="center", bbox=box_entity, fontsize=10, weight="bold")
    ax.text(1.5, 1.8, "COACH / TRAINER", ha="center", va="center", bbox=box_entity, fontsize=10, weight="bold")
    ax.text(9.5, 5.2, "ADMINISTRATOR\n(Sports Officer)", ha="center", va="center", bbox=box_entity, fontsize=10, weight="bold")
    ax.text(9.5, 1.8, "EVENT ORGANIZER", ha="center", va="center", bbox=box_entity, fontsize=10, weight="bold")

    ax.text(5.5, 3.5, "0\n\nSPORTS COMPLEX\nMANAGEMENT\nSYSTEM", ha="center", va="center", bbox=box_proc, fontsize=11, weight="bold")
    ax.text(5.5, 0.8, "D1: sports_complex.db (Relational Database)", ha="center", va="center", bbox=box_store, fontsize=10, weight="bold")

    ax.annotate("Credentials, Booking Request,\nEquipment Request, Inquiries", xy=(4.4, 4.3), xytext=(2.6, 5.2),
                arrowprops=dict(arrowstyle="->", lw=1.3, color="#2563eb"), fontsize=8)
    ax.annotate("Live Scores, Approval Status,\nCertificates, Notifications", xy=(2.6, 4.8), xytext=(4.3, 3.9),
                arrowprops=dict(arrowstyle="->", lw=1.3, color="#059669"), fontsize=8)

    ax.annotate("Attendance Logs, Fitness Scores", xy=(4.3, 3.1), xytext=(2.6, 1.9),
                arrowprops=dict(arrowstyle="->", lw=1.3, color="#2563eb"), fontsize=8)

    ax.annotate("Add Candidates, Approvals,\nScore Overrides, Resolutions", xy=(6.7, 4.3), xytext=(8.4, 5.2),
                arrowprops=dict(arrowstyle="<-", lw=1.3, color="#2563eb"), fontsize=8)
    ax.annotate("Dashboard Metrics,\nInventory Status, Logs", xy=(8.4, 4.7), xytext=(6.7, 3.9),
                arrowprops=dict(arrowstyle="<-", lw=1.3, color="#059669"), fontsize=8)

    ax.annotate("Tournament Schedules,\nTeam Fixtures", xy=(6.7, 3.1), xytext=(8.4, 1.9),
                arrowprops=dict(arrowstyle="<-", lw=1.3, color="#2563eb"), fontsize=8)

    ax.annotate("Read / Write Queries", xy=(5.5, 1.4), xytext=(5.5, 2.3),
                arrowprops=dict(arrowstyle="<->", lw=1.6, color="#d97706"), fontsize=8.5, weight="bold", ha="center")

    plt.title("DFD Level 0 (Context Diagram) — Sports Complex Management System", fontsize=13, weight="bold", pad=15)
    plt.tight_layout()
    plt.savefig('docs/diagrams/dfd_level_0.png', bbox_inches='tight')
    plt.close()

def create_dfd_level_1():
    fig, ax = plt.subplots(figsize=(12, 8), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 8)

    box_p = dict(boxstyle="circle,pad=0.5", fc="#eff6ff", ec="#2563eb", lw=2)
    box_e = dict(boxstyle="square,pad=0.5", fc="#f1f5f9", ec="#334155", lw=2)
    box_d = dict(boxstyle="round,pad=0.4", fc="#fef3c7", ec="#d97706", lw=1.5)

    ax.text(1.5, 4.0, "USER\n(Player / Athlete)", ha="center", va="center", bbox=box_e, fontsize=10, weight="bold")

    procs = [
        (4.5, 6.8, "1.0\nUser Auth"),
        (4.5, 5.2, "2.0\nBrowse Matches\n& Scoreboard"),
        (4.5, 3.6, "3.0\nGround\nBooking"),
        (4.5, 2.0, "4.0\nEquipment\nRequest"),
        (4.5, 0.6, "5.0\nVerify\nCertificate"),
    ]
    for x, y, label in procs:
        ax.text(x, y, label, ha="center", va="center", bbox=box_p, fontsize=8.5, weight="bold")
        ax.annotate("", xy=(x-0.7, y), xytext=(2.3, 4.0), arrowprops=dict(arrowstyle="<->", color="#2563eb", lw=1.2))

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

    plt.title("DFD Level 1 (User / Player Module) — Sports Complex Management System", fontsize=13, weight="bold", pad=15)
    plt.tight_layout()
    plt.savefig('docs/diagrams/dfd_level_1.png', bbox_inches='tight')
    plt.close()

def create_er_diagram():
    fig, ax = plt.subplots(figsize=(14, 10), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 10)

    box_table = dict(boxstyle="square,pad=0.5", fc="#f8fafc", ec="#2563eb", lw=1.8)

    tables = {
        'User / Auth': (2.0, 8.5, "auth_user / UserProfile\n--------------------------\n• id (PK)\n• username, password\n• role (ADMIN/COACH/PLAYER)\n• phone, avatar_url, bio"),
        'Sport': (6.5, 8.5, "api_sport\n--------------------------\n• id (PK)\n• name (Unique)\n• category (Indoor/Outdoor)\n• description, icon"),
        'Team': (11.0, 8.5, "api_team\n--------------------------\n• id (PK)\n• name\n• sport_id (FK)\n• coach_id, captain_id (FK)\n• wins, losses, draws"),
        'PlayerDetail': (2.0, 5.0, "api_playerdetail\n--------------------------\n• id (PK)\n• user_id (FK - 1:1)\n• team_id, sport_id (FK)\n• jersey_no, position\n• matches, runs, fitness_score"),
        'Tournament': (6.5, 5.0, "api_tournament\n--------------------------\n• id (PK)\n• title, sport_id (FK)\n• start_date, end_date\n• venue, prize_pool, status"),
        'Match': (11.0, 5.0, "api_match\n--------------------------\n• id (PK)\n• tournament_id, sport_id (FK)\n• team_a_id, team_b_id (FK)\n• score_team_a, score_team_b\n• status (LIVE/COMPLETED)\n• commentary (JSON)"),
        'Attendance': (2.0, 1.8, "api_attendance\n--------------------------\n• id (PK)\n• player_id, coach_id (FK)\n• date, status (PRESENT/ABSENT)\n• session_type, remarks"),
        'FacilityBooking': (5.5, 1.8, "api_facilitybooking\n--------------------------\n• id (PK)\n• booked_by_id (FK)\n• facility_name, facility_type\n• date, start_time, end_time\n• status (PENDING/APPROVED)"),
        'Equipment & Issue': (9.0, 1.8, "api_equipment / Issue\n--------------------------\n• id (PK)\n• name, sport_id (FK)\n• total_qty, available_qty\n• requested_by_id (FK)\n• status (PENDING/APPROVED)"),
        'Certificate & Feedback': (12.5, 1.8, "api_certificate / Feedback\n--------------------------\n• certificate_code (PK/UUID)\n• player_id, tournament_id (FK)\n• Feedback: name, subject\n• category, status, admin_reply"),
    }

    for name, (x, y, text) in tables.items():
        ax.text(x, y, text, ha="center", va="center", bbox=box_table, fontsize=8, family="monospace")

    ax.annotate("", xy=(4.2, 8.5), xytext=(3.5, 8.5), arrowprops=dict(arrowstyle="<->", lw=1.2, color="#64748b"))
    ax.annotate("", xy=(8.7, 8.5), xytext=(8.0, 8.5), arrowprops=dict(arrowstyle="<->", lw=1.2, color="#64748b"))
    ax.annotate("", xy=(2.0, 6.7), xytext=(2.0, 7.2), arrowprops=dict(arrowstyle="<->", lw=1.2, color="#64748b"))
    ax.annotate("", xy=(6.5, 6.7), xytext=(6.5, 7.3), arrowprops=dict(arrowstyle="<->", lw=1.2, color="#64748b"))
    ax.annotate("", xy=(11.0, 6.7), xytext=(11.0, 7.3), arrowprops=dict(arrowstyle="<->", lw=1.2, color="#64748b"))
    ax.annotate("", xy=(2.0, 3.3), xytext=(2.0, 3.8), arrowprops=dict(arrowstyle="<->", lw=1.2, color="#64748b"))
    ax.annotate("", xy=(5.5, 3.3), xytext=(5.5, 4.0), arrowprops=dict(arrowstyle="<->", lw=1.2, color="#64748b"))
    ax.annotate("", xy=(9.0, 3.3), xytext=(9.0, 4.0), arrowprops=dict(arrowstyle="<->", lw=1.2, color="#64748b"))
    ax.annotate("", xy=(12.0, 3.3), xytext=(12.0, 4.0), arrowprops=dict(arrowstyle="<->", lw=1.2, color="#64748b"))

    plt.title("Entity-Relationship (ER) Schema Diagram — Sports Complex Management System", fontsize=13, weight="bold", pad=15)
    plt.tight_layout()
    plt.savefig('docs/diagrams/er_diagram.png', bbox_inches='tight')
    plt.close()

def create_use_case_diagram():
    fig, ax = plt.subplots(figsize=(12, 8), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 8)

    box_actor = dict(boxstyle="round,pad=0.4", fc="#eff6ff", ec="#1d4ed8", lw=2)
    box_uc = dict(boxstyle="round,pad=0.4", fc="#f0fdf4", ec="#16a34a", lw=1.5)

    rect = patches.Rectangle((3.2, 0.4), 5.6, 7.2, linewidth=2, edgecolor="#2563eb", facecolor="#f8fafc", linestyle="--")
    ax.add_patch(rect)
    ax.text(6.0, 7.3, "Sports Complex Management System (Boundary)", ha="center", va="center", fontsize=10, weight="bold", color="#1e40af")

    ax.text(1.5, 6.0, "ADMINISTRATOR\n(Sports Officer)", ha="center", va="center", bbox=box_actor, fontsize=9, weight="bold")
    ax.text(1.5, 2.5, "COACH / TRAINER", ha="center", va="center", bbox=box_actor, fontsize=9, weight="bold")
    ax.text(10.5, 6.0, "PLAYER / ATHLETE", ha="center", va="center", bbox=box_actor, fontsize=9, weight="bold")
    ax.text(10.5, 2.5, "EVENT ORGANIZER", ha="center", va="center", bbox=box_actor, fontsize=9, weight="bold")

    ucs = [
        (6.0, 6.6, "UC1: Register & Onboard Candidates"),
        (6.0, 5.8, "UC2: Live Scoreboard & Commentary"),
        (6.0, 5.0, "UC3: Facility & Ground Slot Booking"),
        (6.0, 4.2, "UC4: Equipment Inventory & Issuance"),
        (6.0, 3.4, "UC5: Mark & Track Squad Attendance"),
        (6.0, 2.6, "UC6: Generate & Verify Digital Certificate"),
        (6.0, 1.8, "UC7: Tournaments & Team Rosters"),
        (6.0, 1.0, "UC8: Submit Grievances & Support Inquiries"),
    ]

    for x, y, text in ucs:
        ax.text(x, y, text, ha="center", va="center", bbox=box_uc, fontsize=8.5)

    for _, y, _ in ucs[:5]:
        ax.annotate("", xy=(4.6, y), xytext=(2.6, 6.0), arrowprops=dict(arrowstyle="-", color="#64748b", lw=1))
    for _, y, _ in ucs[3:7]:
        ax.annotate("", xy=(4.6, y), xytext=(2.6, 2.5), arrowprops=dict(arrowstyle="-", color="#64748b", lw=1))
    for _, y, _ in [ucs[1], ucs[2], ucs[3], ucs[5], ucs[7]]:
        ax.annotate("", xy=(7.4, y), xytext=(9.4, 6.0), arrowprops=dict(arrowstyle="-", color="#64748b", lw=1))
    for _, y, _ in [ucs[1], ucs[6]]:
        ax.annotate("", xy=(7.4, y), xytext=(9.4, 2.5), arrowprops=dict(arrowstyle="-", color="#64748b", lw=1))

    plt.title("UML Use Case Diagram — Sports Complex Management System", fontsize=13, weight="bold", pad=15)
    plt.tight_layout()
    plt.savefig('docs/diagrams/use_case_diagram.png', bbox_inches='tight')
    plt.close()

if __name__ == '__main__':
    create_flowchart()
    create_dfd_level_0()
    create_dfd_level_1()
    create_er_diagram()
    create_use_case_diagram()
    print("[OK] All diagrams generated successfully!")
