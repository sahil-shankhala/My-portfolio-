import os

with open("generate_full_project_report.py", "r", encoding="utf-8") as f:
    code = f.read()

# 1. Update Chapter 3 Diagrams (lines 414 to 435)
old_ch3 = """    # DFD LEVEL 0 & LEVEL 1
    add_h2(doc, "3.4 Data Flow Diagrams (DFD All Diagrams)")
    add_body_p(doc, "Data Flow Diagrams trace the flow of information across external actors, internal business processes, and persistent data stores:")
    add_body_p(doc, "3.4.1 DFD Level 0 (Context Diagram):", bold=True)
    add_body_p(doc, "The Level 0 Context Diagram represents the entire system as a singular process (Process 0) interacting with four primary external entities (Admin, Coach, Player, Event Organizer) and the relational database store.")
    add_figure(doc, 'docs/diagrams/dfd_level_0.png', "Figure 3.2: DFD Level 0 (Context Diagram) - Sports Complex Management System", 5.8)

    add_body_p(doc, "3.4.2 DFD Level 1 (User / Player Module):", bold=True)
    add_body_p(doc, "The Level 1 diagram decomposes the primary athlete/player interactions into distinct functional processes: Authentication (1.0), Match & Scoreboard Lookup (2.0), Facility Slot Reservation (3.0), Equipment Gear Checkout (4.0), and Digital Certificate Verification (5.0), illustrating their respective read/write relationships with database tables.")
    add_figure(doc, 'docs/diagrams/dfd_level_1.png', "Figure 3.3: DFD Level 1 (User / Player Module Decomposition)", 5.8)

    doc.add_page_break()

    # ER DIAGRAM & USE CASE DIAGRAM
    add_h2(doc, "3.5 Entity-Relationship (ER) Diagram & Description")
    add_body_p(doc, "The Entity-Relationship (ER) Diagram defines the relational architecture, primary keys (PK), foreign keys (FK), and multiplicity constraints governing the 14 database models:")
    add_figure(doc, 'docs/diagrams/er_diagram.png', "Figure 3.4: Complete Entity-Relationship (ER) Schema Diagram", 6.2)

    add_h2(doc, "3.8 Use Case Diagram & Actor Matrix")
    add_body_p(doc, "The UML Use Case Diagram documents functional interactions within system boundaries across all four actor roles:")
    add_figure(doc, 'docs/diagrams/use_case_diagram.png', "Figure 3.5: UML Use Case Diagram - Sports Complex Management System", 5.8)"""

new_ch3 = """    # DFD LEVEL 0, 1 & 2
    add_h2(doc, "3.4 Data Flow Diagrams (DFD All Diagrams)")
    add_body_p(doc, "Data Flow Diagrams trace the flow of information across external actors, internal business processes, and persistent data stores:")
    add_body_p(doc, "3.4.1 DFD Level 0 (Context Diagram):", bold=True)
    add_body_p(doc, "The Level 0 Context Diagram represents the entire system as a singular process (Process 0) interacting with four primary external entities (Admin, Coach, Player, Event Organizer) and the relational database store.")
    add_figure(doc, 'docs/diagrams/dfd_level_0.png', "Figure 3.2: DFD Level 0 (Context Diagram) - Sports Complex Management System", 5.8)

    add_body_p(doc, "3.4.2 DFD Level 1 (Athlete & Coach Module):", bold=True)
    add_body_p(doc, "The Level 1 diagram decomposes athlete and coach interactions into distinct functional processes: Authentication (1.0), Match & Scoreboard Lookup (2.0), Facility Slot Reservation (3.0), Equipment Gear Checkout (4.0), and Digital Certificate Verification (5.0).")
    add_figure(doc, 'docs/diagrams/dfd_level_1_user.png', "Figure 3.3: DFD Level 1 (Athlete & Coach Module Decomposition)", 5.8)

    add_body_p(doc, "3.4.3 DFD Level 1 (Admin & Organization Governance Module):", bold=True)
    add_body_p(doc, "The Administrative DFD Level 1 diagram details institutional governance workflows: Charter Teams & Appoint Coaches (1.0), Tournament Scheduling (2.0), Ground Approval (3.0), Inventory Control (4.0), and Issuing Verified Certificates (5.0).")
    add_figure(doc, 'docs/diagrams/dfd_level_1_admin.png', "Figure 3.4: DFD Level 1 (Admin & Organization Governance Module)", 5.8)

    add_body_p(doc, "3.4.4 DFD Level 2 (Detailed Functional Decomposition):", bold=True)
    add_body_p(doc, "DFD Level 2 decomposes coaching operations: Mark Daily Match Attendance in Round Figures (2.1), Record Player Biometric Test Reports (2.2), Update Live Scorepad & Ball-by-Ball Feed (2.3), and Select Squad Members (2.4).")
    add_figure(doc, 'docs/diagrams/dfd_level_2.png', "Figure 3.5: DFD Level 2 (Detailed Process Decomposition)", 5.8)

    doc.add_page_break()

    # ER DIAGRAM
    add_h2(doc, "3.5 Entity-Relationship (ER) Diagram & Description")
    add_body_p(doc, "The Entity-Relationship (ER) Diagram defines the relational architecture, primary keys (PK), foreign keys (FK), and multiplicity constraints governing all 16 database models:")
    add_figure(doc, 'docs/diagrams/er_diagram.png', "Figure 3.6: Complete Entity-Relationship (ER) Schema Diagram", 6.2)

    # STATE CHART DIAGRAM
    add_h2(doc, "3.6 State Chart Diagram")
    add_body_p(doc, "The State Chart Diagram illustrates the complete lifecycle states of matches, facility bookings, and equipment loan workflows:")
    add_figure(doc, 'docs/diagrams/state_chart_diagram.png', "Figure 3.7: System State Transition Diagram", 5.8)

    # SEQUENCE DIAGRAM
    add_h2(doc, "3.7 Sequence Diagram")
    add_body_p(doc, "The Sequence Diagram models the chronological message exchange between user agents, the React frontend, Django REST API, and SQLite database during ground booking and match scorepad updates:")
    add_figure(doc, 'docs/diagrams/sequence_diagram.png', "Figure 3.8: UML Sequence Diagram (Ground Reservation & Score Updates)", 5.8)

    # USE CASE DIAGRAM
    add_h2(doc, "3.8 Use Case Diagram & Actor Matrix")
    add_body_p(doc, "The UML Use Case Diagram documents functional interactions within system boundaries across all four actor roles (Admin, Coach, Player, Organizer):")
    add_figure(doc, 'docs/diagrams/use_case_diagram.png', "Figure 3.9: UML Use Case Diagram - Sports Complex Management System", 5.8)"""

# 2. Update Chapter 4 Data Dictionary to all 16 tables with screenshots
old_ch4_start = '    # CHAPTER 4: DATA DICTIONARY\n    add_h1(doc, "CHAPTER 4: DATA DICTIONARY")'
old_ch4_end = '    for title, rows in tables_dict:\n        add_h3(doc, title)\n        create_table(doc, ["Field Name", "Data Type", "Keys & Constraints", "Functional Description"], rows, [1.4, 1.2, 2.0, 2.4])'

new_ch4 = """    # CHAPTER 4: DATA DICTIONARY
    add_h1(doc, "CHAPTER 4: DATA DICTIONARY")
    add_body_p(doc, "A Data Dictionary defines the exact technical specifications, field types, primary/foreign key constraints, nullability, and functional descriptions for all 16 database tables implemented within the Sports Complex Management System.")
    add_body_p(doc, "Below, every database entity is accompanied by its full relational schema definition and an authentic live screenshot captured directly from the database management administration:")

    tables_dict = [
        ("4.1 auth_user (Django Core Authentication Users)", [
            ("id", "INT", "PRIMARY KEY, AUTO_INCREMENT", "Unique core user account identifier"),
            ("username", "VARCHAR(150)", "UNIQUE, NOT NULL", "Unique login username"),
            ("first_name", "VARCHAR(150)", "DEFAULT: ''", "First legal name of member"),
            ("last_name", "VARCHAR(150)", "DEFAULT: ''", "Last surname of member"),
            ("email", "VARCHAR(254)", "NOT NULL", "Email address for notifications"),
            ("password", "VARCHAR(128)", "NOT NULL (PBKDF2/SHA256)", "Cryptographically hashed password vault"),
            ("is_staff", "BOOLEAN", "DEFAULT: FALSE", "Grants access to admin portal"),
            ("is_active", "BOOLEAN", "DEFAULT: TRUE", "Account status active or suspended"),
            ("date_joined", "DATETIME", "AUTO_NOW_ADD", "Timestamp of account registration"),
        ], "users table.png"),

        ("4.2 api_userprofile (Extended User Profile & Access Roles)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique internal profile identifier"),
            ("user_id", "INT", "FOREIGN KEY -> auth_user.id (1:1), NOT NULL", "Linked Django authentication user record"),
            ("role", "VARCHAR(20)", "CHOICES: ADMIN, COACH, PLAYER, ORGANIZER", "Access control role assigned to user"),
            ("phone", "VARCHAR(20)", "DEFAULT: ''", "Contact telephone or mobile number"),
            ("avatar_url", "VARCHAR(500)", "DEFAULT: Unsplash Avatar URL", "URL pointing to user's profile image"),
            ("bio", "TEXT", "DEFAULT: ''", "Athletic biography or qualifications"),
            ("date_of_birth", "DATE", "NULL, BLANK", "Date of birth of player or official"),
            ("emergency_contact", "VARCHAR(100)", "DEFAULT: ''", "Emergency relative or guardian contact"),
            ("created_at", "DATETIME", "AUTO_NOW_ADD", "Timestamp of profile creation"),
        ], "users profile table.png"),

        ("4.3 api_sport (Sports Categories & Catalogs)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique sport category identifier"),
            ("name", "VARCHAR(100)", "UNIQUE, NOT NULL", "Sport title (e.g. Cricket, Football, Badminton)"),
            ("category", "VARCHAR(50)", "DEFAULT: 'Outdoor'", "Indoor or Outdoor classification"),
            ("description", "TEXT", "DEFAULT: ''", "Rules, overview, and facility requirements"),
            ("icon", "VARCHAR(50)", "DEFAULT: 'trophy'", "Icon name used in frontend interface"),
        ], "sports data table.png"),

        ("4.4 api_team (Athletic Teams & Squads)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique team identifier"),
            ("name", "VARCHAR(120)", "NOT NULL", "Official team name (e.g. Phoenix Warriors)"),
            ("sport_id", "BIGINT", "FOREIGN KEY -> api_sport.id, NOT NULL", "Sport category associated with this team"),
            ("organization_id", "BIGINT", "FOREIGN KEY -> api_organization.id, NULL", "Sponsoring sports organization"),
            ("coach_id", "INT", "FOREIGN KEY -> auth_user.id, NULL", "Assigned head coach or trainer"),
            ("captain_id", "INT", "FOREIGN KEY -> auth_user.id, NULL", "Appointed team captain"),
            ("logo_url", "VARCHAR(500)", "DEFAULT: ''", "Team emblem URL"),
            ("wins", "INT UNSIGNED", "DEFAULT: 0", "Total competitive matches won"),
            ("losses", "INT UNSIGNED", "DEFAULT: 0", "Total competitive matches lost"),
            ("draws", "INT UNSIGNED", "DEFAULT: 0", "Total drawn or tied matches"),
            ("created_at", "DATETIME", "AUTO_NOW_ADD", "Timestamp of team registration"),
        ], "team data table.png"),

        ("4.5 api_playerdetail (Athlete Demographics & Stats)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique player detail identifier"),
            ("user_id", "INT", "FOREIGN KEY -> auth_user.id (1:1), NOT NULL", "Linked user athlete account"),
            ("team_id", "BIGINT", "FOREIGN KEY -> api_team.id, NULL", "Current team squad membership"),
            ("sport_id", "BIGINT", "FOREIGN KEY -> api_sport.id, NULL", "Primary sport played by athlete"),
            ("position", "VARCHAR(100)", "DEFAULT: 'All-Rounder'", "Playing position (e.g. Batsman, Striker, Goalkeeper)"),
            ("jersey_number", "INT UNSIGNED", "DEFAULT: 10", "Official jersey number on kit"),
            ("matches_played", "INT UNSIGNED", "DEFAULT: 0", "Total official career matches"),
            ("runs_or_goals", "INT UNSIGNED", "DEFAULT: 0", "Cumulative runs scored or goals"),
            ("wickets_or_assists", "INT UNSIGNED", "DEFAULT: 0", "Career wickets taken or assists"),
            ("win_rate", "DECIMAL(5,1)", "DEFAULT: 75.0", "Win rate percentage"),
            ("mvp_awards", "INT UNSIGNED", "DEFAULT: 0", "Player of the match honors"),
            ("fitness_score", "INT UNSIGNED", "DEFAULT: 90", "Trainer fitness evaluation index (0-100%)"),
            ("blood_group", "VARCHAR(10)", "DEFAULT: 'O+'", "Blood group for sports medical safety"),
            ("height_cm", "INT UNSIGNED", "DEFAULT: 178", "Height in centimeters"),
            ("weight_kg", "DECIMAL(5,1)", "DEFAULT: 70.0", "Body weight in kilograms"),
            ("achievements", "TEXT", "DEFAULT: ''", "List of tournament honors and awards"),
            ("updated_at", "DATETIME", "AUTO_NOW", "Timestamp of last performance update"),
        ], "player details.png"),

        ("4.6 api_organization (Sports Clubs & Institutional Organizations)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique organization identifier"),
            ("name", "VARCHAR(150)", "UNIQUE, NOT NULL", "Organization or athletic club name"),
            ("coordinator_name", "VARCHAR(120)", "DEFAULT: 'Sports Secretary'", "Designated club coordinator"),
            ("coordinator_id", "INT", "FOREIGN KEY -> auth_user.id, NULL", "Linked management user account"),
            ("email", "VARCHAR(254)", "DEFAULT: ''", "Official club contact email"),
            ("phone", "VARCHAR(20)", "DEFAULT: ''", "Contact telephone number"),
            ("city", "VARCHAR(100)", "DEFAULT: 'Ahmedabad'", "Base campus location"),
            ("sport_id", "BIGINT", "FOREIGN KEY -> api_sport.id, NULL", "Primary affiliated sport category"),
            ("selected_coach_id", "INT", "FOREIGN KEY -> auth_user.id, NULL", "Appointed head coach"),
            ("active_tournaments_count", "INT UNSIGNED", "DEFAULT: 2", "Sponsored tournament count"),
            ("created_at", "DATETIME", "AUTO_NOW_ADD", "Timestamp of organization charter"),
        ], "organaization data table.png"),

        ("4.7 api_coachhistory (Coach Career Experience & Reviews)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique coach history identifier"),
            ("coach_id", "INT", "FOREIGN KEY -> auth_user.id (1:1), NOT NULL", "Linked coach user account"),
            ("teams_led_count", "INT UNSIGNED", "DEFAULT: 5", "Total teams coached in career"),
            ("winners_count", "INT UNSIGNED", "DEFAULT: 4", "Total tournament championships won"),
            ("win_percentage", "DECIMAL(5,1)", "DEFAULT: 80.0", "Career win percentage"),
            ("experience_years", "INT UNSIGNED", "DEFAULT: 7", "Years of professional coaching experience"),
            ("specialization", "VARCHAR(150)", "DEFAULT: 'Tactical Training'", "Drills and training domain"),
            ("reviews_data", "JSON", "DEFAULT: []", "Array of institutional evaluations and reviews"),
        ], "coach history.png"),

        ("4.8 api_playertestreport (Player Physical Conditioning & Biometrics)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique physical test report identifier"),
            ("player_id", "INT", "FOREIGN KEY -> auth_user.id, NOT NULL", "Evaluated student athlete"),
            ("coach_id", "INT", "FOREIGN KEY -> auth_user.id, NULL", "Testing coach or conditioning trainer"),
            ("fitness_index", "INT UNSIGNED", "DEFAULT: 92", "Overall fitness index (0-100%)"),
            ("sprint_100m_sec", "DECIMAL(4,2)", "DEFAULT: 11.50", "100-meter dash speed in seconds"),
            ("yoyo_stamina_level", "DECIMAL(4,1)", "DEFAULT: 18.2", "Yo-Yo intermittent recovery test level"),
            ("agility_score", "INT UNSIGNED", "DEFAULT: 88", "Shuttle agility rating (0-100)"),
            ("technical_rating", "INT UNSIGNED", "DEFAULT: 90", "Ball handling & technical skill (0-100)"),
            ("coach_remarks", "TEXT", "DEFAULT: ''", "Tactical assessment and readiness observations"),
            ("test_date", "DATE", "AUTO_NOW_ADD", "Date of fitness examination"),
        ], "player test report table.png"),

        ("4.9 api_tournament (Competitions & Leagues)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique tournament identifier"),
            ("title", "VARCHAR(200)", "NOT NULL", "Tournament title (e.g. GTU Annual Cup)"),
            ("sport_id", "BIGINT", "FOREIGN KEY -> api_sport.id, NOT NULL", "Sport code for competition"),
            ("organizer_id", "INT", "FOREIGN KEY -> auth_user.id, NULL", "Designated sports coordinator"),
            ("start_date", "DATE", "NOT NULL", "Commencement date of competition"),
            ("end_date", "DATE", "NOT NULL", "Final / Closing ceremony date"),
            ("venue", "VARCHAR(200)", "NOT NULL", "Hosting ground or stadium complex"),
            ("prize_pool", "VARCHAR(100)", "DEFAULT: 'Trophy & Medals'", "Prize money, trophies, or certificates"),
            ("status", "VARCHAR(20)", "CHOICES: UPCOMING, ONGOING, COMPLETED", "Current stage of tournament"),
            ("description", "TEXT", "DEFAULT: ''", "Tournament rules and format"),
            ("banner_url", "VARCHAR(500)", "DEFAULT: ''", "Tournament banner poster URL"),
        ], "tournaments table.png"),

        ("4.10 api_match (Fixtures & Live Scoreboard)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique fixture identifier"),
            ("tournament_id", "BIGINT", "FOREIGN KEY -> api_tournament.id, NULL", "Parent tournament if league fixture"),
            ("sport_id", "BIGINT", "FOREIGN KEY -> api_sport.id, NOT NULL", "Sport category"),
            ("team_a_id", "BIGINT", "FOREIGN KEY -> api_team.id, NOT NULL", "Home / Team A participant"),
            ("team_b_id", "BIGINT", "FOREIGN KEY -> api_team.id, NOT NULL", "Away / Team B participant"),
            ("match_date", "DATETIME", "NOT NULL", "Scheduled match kickoff timestamp"),
            ("venue", "VARCHAR(200)", "NOT NULL", "Court, pitch, or stadium identifier"),
            ("status", "VARCHAR(20)", "CHOICES: SCHEDULED, LIVE, COMPLETED, CANCELLED", "Live match progression status"),
            ("score_team_a", "VARCHAR(100)", "DEFAULT: '0'", "Current score / overs of Team A"),
            ("score_team_b", "VARCHAR(100)", "DEFAULT: '0'", "Current score / overs of Team B"),
            ("current_detail", "VARCHAR(200)", "DEFAULT: 'Match scheduled'", "Live match summary"),
            ("winner_id", "BIGINT", "FOREIGN KEY -> api_team.id, NULL", "Winning team reference"),
            ("commentary", "JSON", "DEFAULT: []", "Array of ball-by-ball text commentary records"),
            ("updated_at", "DATETIME", "AUTO_NOW", "Timestamp of last score modification"),
        ], "matchs table.png"),

        ("4.11 api_attendance (Round-Figure Match Attendance & Drills)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique attendance record identifier"),
            ("player_id", "INT", "FOREIGN KEY -> auth_user.id, NOT NULL", "Student athlete"),
            ("coach_id", "INT", "FOREIGN KEY -> auth_user.id, NULL", "Coach recording attendance"),
            ("date", "DATE", "NOT NULL", "Date of match or training session"),
            ("status", "VARCHAR(20)", "CHOICES: PRESENT, ABSENT, LATE, EXCUSED", "Daily attendance status"),
            ("session_type", "VARCHAR(30)", "CHOICES: MORNING_DRILL, FITNESS, TACTICAL, MATCH_SIM", "Session classification"),
            ("remarks", "VARCHAR(255)", "DEFAULT: ''", "Coach session notes"),
            ("matches_scheduled", "INT UNSIGNED", "DEFAULT: 5", "Total matches scheduled on date"),
            ("matches_played", "INT UNSIGNED", "DEFAULT: 3", "Round figure match attendance count"),
            ("drills_attended", "INT UNSIGNED", "DEFAULT: 4", "Training drill sessions completed"),
            ("practice_matches", "INT UNSIGNED", "DEFAULT: 2", "Intra-club practice games played"),
            ("selection_status", "VARCHAR(20)", "DEFAULT: 'SELECTED'", "Squad selection status"),
        ], "attandance table.png"),

        ("4.12 api_facilitybooking (Ground & Court Reservations)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique booking reservation identifier"),
            ("facility_name", "VARCHAR(150)", "NOT NULL", "Facility name (e.g. Cricket Turf Pitch 1)"),
            ("facility_type", "VARCHAR(50)", "DEFAULT: 'Outdoor Ground'", "Indoor Hall, Outdoor Ground, Court"),
            ("booked_by_id", "INT", "FOREIGN KEY -> auth_user.id, NOT NULL", "User or organization requesting slot"),
            ("booking_date", "DATE", "NOT NULL", "Reserved date of slot"),
            ("start_time", "TIME", "NOT NULL", "Slot start time"),
            ("end_time", "TIME", "NOT NULL", "Slot expiry time"),
            ("purpose", "VARCHAR(255)", "NOT NULL", "Practice match, squad training, tournament"),
            ("status", "VARCHAR(20)", "CHOICES: PENDING, APPROVED, REJECTED", "Administrative approval status"),
            ("remarks", "VARCHAR(255)", "DEFAULT: ''", "Administrative approval/rejection remarks"),
            ("created_at", "DATETIME", "AUTO_NOW_ADD", "Timestamp of booking creation"),
        ], "facility bookings tables.png"),

        ("4.13 api_equipment & EquipmentIssue (Sports Inventory & Checkout)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique equipment issue log identifier"),
            ("equipment_id", "BIGINT", "FOREIGN KEY -> api_equipment.id, NOT NULL", "Requisitioned gear item"),
            ("requested_by_id", "INT", "FOREIGN KEY -> auth_user.id, NOT NULL", "Coach or athlete requesting equipment"),
            ("organization_id", "BIGINT", "FOREIGN KEY -> api_organization.id, NULL", "Sponsoring organization"),
            ("quantity", "INT UNSIGNED", "DEFAULT: 1", "Requested gear unit count"),
            ("request_date", "DATE", "AUTO_NOW_ADD", "Date of loan requisition"),
            ("expected_return", "DATE", "NOT NULL", "Target return date"),
            ("returned_date", "DATE", "NULL, BLANK", "Actual return timestamp"),
            ("status", "VARCHAR(20)", "CHOICES: PENDING_ORG, PENDING_ADMIN, APPROVED, RETURNED, REJECTED", "Multi-stage workflow state"),
            ("remarks", "VARCHAR(255)", "DEFAULT: ''", "User purpose or match details"),
            ("admin_remarks", "VARCHAR(255)", "DEFAULT: ''", "Stock controller authorization remarks"),
        ], "equipment issues table.png"),

        ("4.14 api_certificate (Digital Verifiable Credentials)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Internal certificate record identifier"),
            ("certificate_code", "VARCHAR(50)", "UNIQUE, NOT NULL", "Cryptographic unique verification code"),
            ("player_id", "INT", "FOREIGN KEY -> auth_user.id, NOT NULL", "Recipient student athlete"),
            ("tournament_id", "BIGINT", "FOREIGN KEY -> api_tournament.id, NULL", "Associated championship"),
            ("title", "VARCHAR(200)", "NOT NULL", "Certificate of Merit & Participation"),
            ("achievement", "VARCHAR(200)", "NOT NULL", "Champion - 1st Place / Best Performer"),
            ("event_name", "VARCHAR(200)", "NOT NULL", "University Annual Sports Championship"),
            ("issue_date", "DATE", "AUTO_NOW_ADD", "Date of official credential issuance"),
            ("signed_by", "VARCHAR(100)", "DEFAULT: 'Sports Director'", "Authorizing sports authority signature"),
        ], "certificates table.png"),

        ("4.15 api_feedback (Inquiries & Support Grievance Portal)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique feedback inquiry identifier"),
            ("user_id", "INT", "FOREIGN KEY -> auth_user.id, NULL", "Submitting user account"),
            ("name", "VARCHAR(120)", "NOT NULL", "Full name of submitting athlete"),
            ("email", "VARCHAR(254)", "NOT NULL", "Contact email address"),
            ("category", "VARCHAR(20)", "CHOICES: GENERAL, EQUIPMENT, GROUND, COACHING, TOURNAMENT", "Subject matter classification"),
            ("subject", "VARCHAR(200)", "NOT NULL", "Inquiry or defect summary headline"),
            ("message", "TEXT", "NOT NULL", "Full detailed description of grievance/query"),
            ("status", "VARCHAR(20)", "CHOICES: PENDING, IN_PROGRESS, RESOLVED", "Administrative resolution progress"),
            ("admin_reply", "TEXT", "DEFAULT: ''", "Official response from sports administration"),
            ("target_role", "VARCHAR(20)", "DEFAULT: 'ADMIN'", "Addressed role (ADMIN, ORGANIZER, COACH)"),
            ("sender_role", "VARCHAR(20)", "DEFAULT: 'PLAYER'", "Sender role (PLAYER, COACH, ORGANIZER)"),
            ("created_at", "DATETIME", "AUTO_NOW_ADD", "Timestamp of grievance submission"),
        ], "feedbacks table.png"),

        ("4.16 api_notification (Broadcast Alerts & Activity Feeds)", [
            ("id", "BIGINT", "PRIMARY KEY, AUTO_INCREMENT", "Unique notification identifier"),
            ("recipient_id", "INT", "FOREIGN KEY -> auth_user.id, NULL", "Target recipient (NULL = Broadcast to all)"),
            ("target_role", "VARCHAR(20)", "DEFAULT: 'ALL'", "Target role (ADMIN, ORGANIZER, COACH, PLAYER, ALL)"),
            ("title", "VARCHAR(200)", "NOT NULL", "Broadcast headline / title"),
            ("message", "TEXT", "NOT NULL", "Detailed notice / alert description"),
            ("category", "VARCHAR(20)", "CHOICES: MATCH, TOURNAMENT, BOOKING, EQUIPMENT, GENERAL", "Alert classification"),
            ("is_read", "BOOLEAN", "DEFAULT: FALSE", "Acknowledgement status"),
            ("created_at", "DATETIME", "AUTO_NOW_ADD", "Timestamp of broadcast issue"),
        ], "notification data table.png"),
    ]

    for idx, (title, rows, img_file) in enumerate(tables_dict, start=1):
        add_h3(doc, title)
        create_table(doc, ["Field Name", "Data Type", "Keys & Constraints", "Functional Description"], rows, [1.4, 1.2, 2.0, 2.4])
        img_path = os.path.join('docs/diagrams/tables', img_file)
        if os.path.exists(img_path):
            add_figure(doc, img_path, f"Figure 4.{idx}: Live Database Table Record Screenshot — {title.split('(')[0].strip()}", width_inches=6.0)"""

# 3. Update Chapter 5 UI screens (Section 5.2)
old_ch5 = """    add_h2(doc, "5.2 Visual Interface & Screen Implementations")
    add_body_p(doc, "Figure 5.1 depicts the Live Scoreboard interface designed for low-latency score tracking and live ball-by-ball commentary:")
    add_figure(doc, 'docs/diagrams/fig_scoreboard.png', "Figure 5.1: Live Interactive Scoreboard with Ball-by-Ball Updates", 5.8)

    add_body_p(doc, "Figure 5.2 illustrates the Centralized Athletics and Facilities Dashboard displaying aggregate metric counters and operational cards:")
    add_figure(doc, 'docs/diagrams/fig_dashboard.png', "Figure 5.2: Centralized Athletics & Facility Administration Dashboard", 5.8)

    add_body_p(doc, "Figure 5.3 demonstrates the Digital Certificate of Merit featuring cryptographic verification UUID and QR code validation:")
    add_figure(doc, 'docs/diagrams/fig_certificate.png', "Figure 5.3: Verifiable Digital Sports Certificate with Alphanumeric UUID", 5.8)"""

new_ch5 = """    add_h2(doc, "5.2 Visual Interface & Screen Implementations")
    add_body_p(doc, "Figure 5.1 depicts the Centralized Athletics and Facilities Dashboard displaying aggregate metric counters, live match status, and operational shortcut cards:")
    add_figure(doc, 'docs/diagrams/fig_dashboard.png', "Figure 5.1: Centralized Athletics & Facility Administration Dashboard", 5.8)

    add_body_p(doc, "Figure 5.2 demonstrates the Multi-Role Registration and Login interface with institutional security guardrails protecting admin accounts:")
    add_figure(doc, 'docs/diagrams/fig_login_roles.png', "Figure 5.2: Multi-Role Authentication & Access Guardrails", 5.8)

    add_body_p(doc, "Figure 5.3 depicts the Live Scoreboard interface designed for low-latency score tracking and live ball-by-ball commentary:")
    add_figure(doc, 'docs/diagrams/fig_scoreboard.png', "Figure 5.3: Live Interactive Scoreboard with Ball-by-Ball Updates", 5.8)

    add_body_p(doc, "Figure 5.4 demonstrates the Teams View & Squad Management interface for managing rosters, team captains, and match statistics:")
    add_figure(doc, 'docs/diagrams/fig_teams_squad.png', "Figure 5.4: Teams View & Squad Management Portal", 5.8)

    add_body_p(doc, "Figure 5.5 illustrates Coach Management & Appointment Portal showing coach career performance, teams led, and win percentage:")
    add_figure(doc, 'docs/diagrams/fig_coaches.png', "Figure 5.5: Coach Management & Team Appointment Portal", 5.8)

    add_body_p(doc, "Figure 5.6 showcases the Round-Figure Match Attendance and Training Drills sheet:")
    add_figure(doc, 'docs/diagrams/fig_attendance.png', "Figure 5.6: Round-Figure Match Attendance & Tactical Drills Sheet", 5.8)

    add_body_p(doc, "Figure 5.7 illustrates Sports Facilities & Floodlit Ground Reservations with conflict detection:")
    add_figure(doc, 'docs/diagrams/fig_facilities.png', "Figure 5.7: Sports Facilities & Ground Booking Reservations", 5.8)

    add_body_p(doc, "Figure 5.8 depicts Equipment Inventory Control and Multi-Stage Loan Issuance tracking:")
    add_figure(doc, 'docs/diagrams/fig_equipment.png', "Figure 5.8: Equipment Inventory & Multi-Stage Gear Issuance", 5.8)

    add_body_p(doc, "Figure 5.9 demonstrates the Digital Certificate of Merit featuring cryptographic verification UUID and QR code validation:")
    add_figure(doc, 'docs/diagrams/fig_certificate.png', "Figure 5.9: Verifiable Digital Sports Certificate with Alphanumeric UUID", 5.8)

    add_body_p(doc, "Figure 5.10 showcases the Mobile Responsive PWA Interface with Quick QR scanner access:")
    add_figure(doc, 'docs/diagrams/fig_mobile_responsive.png', "Figure 5.10: Mobile Responsive UI & Instant QR Scanner", 5.8)

    add_body_p(doc, "Figure 5.11 depicts the Multi-Container Docker Deployment Architecture with Nginx reverse proxy:")
    add_figure(doc, 'docs/diagrams/fig_docker_arch.png', "Figure 5.11: Multi-Container Docker Deployment Architecture", 5.8)"""

# Perform replacements using normalized newlines
code_norm = code.replace("\r\n", "\n")
old_ch3_norm = old_ch3.replace("\r\n", "\n")
new_ch3_norm = new_ch3.replace("\r\n", "\n")
old_ch5_norm = old_ch5.replace("\r\n", "\n")
new_ch5_norm = new_ch5.replace("\r\n", "\n")

if old_ch3_norm in code_norm:
    code_norm = code_norm.replace(old_ch3_norm, new_ch3_norm)
    print("[OK] Replaced Chapter 3 section")
else:
    print("[WARN] Old Chapter 3 section not found verbatim")

# Replace Chapter 4
# Find from old_ch4_start to "doc.add_page_break()\n\n    # =========================================================================\n    # CHAPTER 5: IMPLEMENTATION"
idx1 = code_norm.find('    # CHAPTER 4: DATA DICTIONARY\n    add_h1(doc, "CHAPTER 4: DATA DICTIONARY")')
idx2 = code_norm.find('    # CHAPTER 5: IMPLEMENTATION')
if idx1 != -1 and idx2 != -1:
    code_norm = code_norm[:idx1] + new_ch4 + "\n\n    doc.add_page_break()\n\n    # =========================================================================\n" + code_norm[idx2:]
    print("[OK] Replaced Chapter 4 section with all 16 tables and screenshots")
else:
    print(f"[WARN] Chapter 4 indices: idx1={idx1}, idx2={idx2}")

if old_ch5_norm in code_norm:
    code_norm = code_norm.replace(old_ch5_norm, new_ch5_norm)
    print("[OK] Replaced Chapter 5 section")
else:
    print("[WARN] Old Chapter 5 section not found verbatim")

with open("generate_full_project_report.py", "w", encoding="utf-8") as f:
    f.write(code_norm)

print("[SUCCESS] generate_full_project_report.py updated successfully!")
