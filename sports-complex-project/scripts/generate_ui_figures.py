import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

os.makedirs('docs/diagrams', exist_ok=True)

def generate_scoreboard_fig():
    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)

    # Browser / Window frame
    frame = patches.FancyBboxPatch((0.2, 0.2), 9.6, 5.6, boxstyle="round,pad=0.2", fc="#0f172a", ec="#334155", lw=2)
    ax.add_patch(frame)

    # Header bar
    ax.text(0.6, 5.3, "● ● ●  Sports Complex Portal — LIVE MATCH SCOREBOARD", color="#94a3b8", fontsize=10, weight="bold")
    ax.plot([0.2, 9.8], [5.0, 5.0], color="#1e293b", lw=1.5)

    # Scorecard Box
    card = patches.FancyBboxPatch((0.6, 2.4), 8.8, 2.3, boxstyle="round,pad=0.3", fc="#1e293b", ec="#ef4444", lw=2)
    ax.add_patch(card)

    ax.text(0.9, 4.2, "CRICKET  |  GTU INTER-COLLEGE CHAMPIONSHIP 2026", color="#38bdf8", fontsize=9, weight="bold")
    ax.text(8.8, 4.2, "● LIVE NOW", color="#ef4444", fontsize=10, weight="bold", ha="right")

    ax.text(0.9, 3.5, "GTU TITANS: 178/4 (18.2 ov)   vs   CAMPUS KINGS: 174/6 (20.0 ov)", color="#ffffff", fontsize=12, weight="bold")
    ax.text(0.9, 2.9, "Rahul Prajapati: 68* (42b, 7x4, 3x6)  |  Current Partnership: 45 (24b)", color="#a7f3d0", fontsize=10)
    ax.text(0.9, 2.5, "Titan Strikers need 5 runs in 10 balls to win the Championship Trophy!", color="#fbbf24", fontsize=9.5, style="italic")

    # Commentary Box
    comm_box = patches.FancyBboxPatch((0.6, 0.5), 8.8, 1.6, boxstyle="round,pad=0.2", fc="#111827", ec="#374151", lw=1)
    ax.add_patch(comm_box)
    ax.text(0.9, 1.7, "Ball-by-Ball Live Commentary Stream:", color="#e2e8f0", fontsize=9.5, weight="bold")
    ax.text(0.9, 1.3, "18.2: SIX! Smashed over long-on by Rahul Prajapati! Maximum into the student stand!", color="#34d399", fontsize=9)
    ax.text(0.9, 0.9, "18.1: 1 Run. Tucked towards deep mid-wicket for a quick single, good running between wickets.", color="#cbd5e1", fontsize=9)

    plt.tight_layout()
    plt.savefig('docs/diagrams/fig_scoreboard.png', bbox_inches='tight')
    plt.close()

def generate_dashboard_fig():
    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)

    frame = patches.FancyBboxPatch((0.2, 0.2), 9.6, 5.6, boxstyle="round,pad=0.2", fc="#f8fafc", ec="#cbd5e1", lw=2)
    ax.add_patch(frame)

    ax.text(0.6, 5.3, "● ● ●  Sports Complex Portal — ADMIN & ATHLETICS DASHBOARD", color="#475569", fontsize=10, weight="bold")
    ax.plot([0.2, 9.8], [5.0, 5.0], color="#e2e8f0", lw=1.5)

    # 4 Stat Cards
    stats = [
        (0.6, 3.6, 2.0, 1.1, "142", "Registered Athletes", "#eff6ff", "#1d4ed8"),
        (2.9, 3.6, 2.0, 1.1, "8", "Active Teams", "#f0fdf4", "#15803d"),
        (5.2, 3.6, 2.0, 1.1, "3", "Live Tournaments", "#faf5ff", "#7e22ce"),
        (7.5, 3.6, 1.9, 1.1, "96.4%", "Facility Utilization", "#fffbeb", "#b45309"),
    ]
    for x, y, w, h, val, label, bg, col in stats:
        card = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.2", fc=bg, ec=col, lw=1.5)
        ax.add_patch(card)
        ax.text(x + w/2, y + 0.65, val, color=col, fontsize=15, weight="bold", ha="center")
        ax.text(x + w/2, y + 0.25, label, color="#475569", fontsize=8.5, ha="center")

    # Quick modules banner
    m_box = patches.FancyBboxPatch((0.6, 0.6), 8.8, 2.6, boxstyle="round,pad=0.3", fc="#ffffff", ec="#e2e8f0", lw=1.5)
    ax.add_patch(m_box)
    ax.text(0.9, 2.8, "Operational Modules & Live Operations Overview", color="#1e293b", fontsize=11, weight="bold")
    
    rows = [
        ("• Live Scoreboard Engine:", "Cricket (Finals Ongoing), Football (Kickoff 4 PM), Badminton (Court 2)"),
        ("• Ground Slot Reservations:", "Synthetic Turf Booked (4-6 PM), Main Oval Available"),
        ("• Equipment Management:", "SG Cricket Kits: 8/10 Available | Yonex Racquets: 12/12 Available"),
        ("• Digital Verifiable Passes:", "Certificates issued with QR code & UUID validation endpoints"),
    ]
    for i, (head, desc) in enumerate(rows):
        ax.text(0.9, 2.3 - (i * 0.45), f"{head} {desc}", color="#334155", fontsize=9)

    plt.tight_layout()
    plt.savefig('docs/diagrams/fig_dashboard.png', bbox_inches='tight')
    plt.close()

def generate_certificate_fig():
    fig, ax = plt.subplots(figsize=(10, 6.2), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6.2)

    border = patches.FancyBboxPatch((0.3, 0.3), 9.4, 5.6, boxstyle="square,pad=0.2", fc="#fffdfa", ec="#d97706", lw=4)
    ax.add_patch(border)
    inner = patches.FancyBboxPatch((0.5, 0.5), 9.0, 5.2, boxstyle="square,pad=0.2", fc="#ffffff", ec="#fbbf24", lw=1.5, linestyle="--")
    ax.add_patch(inner)

    ax.text(5.0, 5.1, "GUJARAT TECHNOLOGICAL UNIVERSITY", color="#1e3a8a", fontsize=12, weight="bold", ha="center")
    ax.text(5.0, 4.6, "SPORTS DIRECTORATE & ATHLETICS BOARD", color="#b45309", fontsize=9.5, weight="bold", ha="center")
    ax.text(5.0, 4.0, "CERTIFICATE OF MERIT & PARTICIPATION", color="#111827", fontsize=15, weight="bold", ha="center")

    ax.text(5.0, 3.3, "This is to certify that athlete PRAJAPATI RAHUL (Reg No: 243180601080)\nof Titans Cricket Squad has achieved 1st Place (Champions)\nin the Annual GTU Inter-College Cricket Championship 2026.", color="#374151", fontsize=10, ha="center", multialignment="center", linespacing=1.4)

    # QR and Verification
    qr_box = patches.FancyBboxPatch((1.0, 0.9), 1.6, 1.6, boxstyle="square,pad=0.1", fc="#f8fafc", ec="#1e293b", lw=1.5)
    ax.add_patch(qr_box)
    ax.text(1.8, 1.7, "■ ■ ■\n■ □ ■\n■ ■ ■", color="#0f172a", fontsize=10, ha="center", weight="bold")
    ax.text(1.8, 0.65, "Scan to Verify Authenticity", color="#64748b", fontsize=7.5, ha="center")

    ax.text(5.0, 1.4, "Certificate Verification UUID:\nGTU-SCMS-2026-CHAMP-01", color="#1d4ed8", fontsize=9.5, weight="bold", ha="center")

    ax.text(8.5, 1.4, "_____________________\nSports Director\nUniversity Sports Council", color="#1f2937", fontsize=8.5, ha="center")

    plt.tight_layout()
    plt.savefig('docs/diagrams/fig_certificate.png', bbox_inches='tight')
    plt.close()

if __name__ == '__main__':
    generate_scoreboard_fig()
    generate_dashboard_fig()
    generate_certificate_fig()
    print("[OK] UI Figures generated successfully!")

