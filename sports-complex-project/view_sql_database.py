"""
Interactive SQL Console & Table Viewer for Sports Complex Management System
Use this script to demonstrate the SQL database directly to external examiners.
"""

import sqlite3
import os
import sys

# Ensure clean UTF-8 printing on Windows cmd / PowerShell
if sys.platform.startswith('win'):
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'backend', 'db.sqlite3')

def get_connection():
    if not os.path.exists(DB_PATH):
        print(f"[ERROR] Database file not found at: {DB_PATH}")
        sys.exit(1)
    return sqlite3.connect(DB_PATH)

def print_separator(char="=", length=75):
    print(char * length)

def list_all_tables(conn):
    cur = conn.cursor()
    cur.execute("""
        SELECT name FROM sqlite_master 
        WHERE type='table' AND name NOT LIKE 'sqlite_%' AND name NOT LIKE 'django_session'
        ORDER BY 
            CASE WHEN name LIKE 'api_%' THEN 1 WHEN name LIKE 'auth_%' THEN 2 ELSE 3 END,
            name
    """)
    tables = [r[0] for r in cur.fetchall()]
    
    print("\n" + "=" * 70)
    print(" [DATABASE TABLES] - SPORTS COMPLEX MANAGEMENT SYSTEM")
    print("=" * 70)
    print(f"{'#':<4} {'SQL Table Name':<38} {'Total Records':<15}")
    print("-" * 70)
    
    for i, tbl in enumerate(tables, 1):
        try:
            cnt = conn.cursor().execute(f'SELECT COUNT(*) FROM "{tbl}"').fetchone()[0]
        except Exception:
            cnt = "N/A"
        print(f"{i:<4} {tbl:<38} {cnt:<15}")
    print("=" * 70)
    return tables

def show_table_data(conn, table_name, limit=10):
    cur = conn.cursor()
    try:
        cur.execute(f'SELECT * FROM "{table_name}" LIMIT {limit}')
        rows = cur.fetchall()
        columns = [desc[0] for desc in cur.description]
    except Exception as e:
        print(f"[ERROR] Could not fetch data: {e}")
        return

    print(f"\n>> DATA PREVIEW: Table [{table_name}] (First {len(rows)} rows):")
    print_separator("-")
    
    # Print columns
    header = " | ".join(f"{col[:18]:<18}" for col in columns[:7])
    print(header)
    print_separator("-")
    
    for row in rows:
        formatted_row = " | ".join(f"{str(val)[:18]:<18}" for val in row[:7])
        print(formatted_row)
    print_separator("-")

def run_custom_query(conn, query):
    cur = conn.cursor()
    try:
        cur.execute(query)
        q_upper = query.strip().upper()
        if q_upper.startswith("SELECT") or q_upper.startswith("PRAGMA") or q_upper.startswith("EXPLAIN"):
            rows = cur.fetchall()
            columns = [desc[0] for desc in cur.description] if cur.description else []
            
            print(f"\n[QUERY RESULT] ({len(rows)} rows returned):")
            print_separator("-")
            print(" | ".join(f"{c:<16}" for c in columns[:8]))
            print_separator("-")
            for r in rows[:20]:
                print(" | ".join(f"{str(v)[:16]:<16}" for v in r[:8]))
            if len(rows) > 20:
                print(f"... and {len(rows) - 20} more rows.")
            print_separator("-")
        else:
            conn.commit()
            print(f"\n[SUCCESS] Query executed successfully. Rows affected: {cur.rowcount}")
    except Exception as e:
        print(f"\n[SQL ERROR]: {e}")

def main():
    conn = get_connection()
    tables = list_all_tables(conn)
    
    print("\n[EXAMINER DEMO OPTIONS]")
    print(" -> Enter table number (1-{}) to preview table records".format(len(tables)))
    print(" -> Type any SQL query (e.g. SELECT * FROM api_player;)")
    print(" -> Type 'tables' to list tables again")
    print(" -> Type 'exit' to quit\n")
    
    while True:
        try:
            cmd = input("SQL> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting SQL Console. Goodbye!")
            break
            
        if not cmd:
            continue
        if cmd.lower() in ('exit', 'quit', 'q'):
            print("Closing database connection. Done.")
            break
        elif cmd.lower() == 'tables':
            tables = list_all_tables(conn)
        elif cmd.isdigit() and 1 <= int(cmd) <= len(tables):
            selected_table = tables[int(cmd) - 1]
            show_table_data(conn, selected_table)
        else:
            run_custom_query(conn, cmd)

if __name__ == '__main__':
    main()
