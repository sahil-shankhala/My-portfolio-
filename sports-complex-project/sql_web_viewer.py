"""
Standalone Zero-Dependency Web-Based SQL Database Viewer
for Sports Complex Management System (SQLite)

Designed for academic viva and examiner demonstrations.
Serves on http://localhost:8080 without requiring external pip packages.
"""

import http.server
import socketserver
import sqlite3
import json
import os
import sys
import urllib.parse
import time

if sys.platform.startswith('win'):
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

PORT = int(os.environ.get("SQL_VIEWER_PORT", 8080))
DB_PATH = os.environ.get("SQL_DB_PATH", os.path.join(os.path.dirname(os.path.abspath(__file__)), "backend", "db.sqlite3"))

def get_db():
    if not os.path.exists(DB_PATH):
        raise FileNotFoundError(f"Database not found at {DB_PATH}")
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

HTML_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Sports Complex — SQL Database Visualizer</title>
  <link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🗄️</text></svg>">
  <style>
    :root {
      --bg: #0f172a;
      --sidebar-bg: #1e293b;
      --card-bg: #1e293b;
      --border: #334155;
      --text: #f8fafc;
      --text-muted: #94a3b8;
      --accent: #3b82f6;
      --accent-hover: #2563eb;
      --success: #10b981;
      --warning: #f59e0b;
      --danger: #ef4444;
      --font-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      background: var(--bg);
      color: var(--text);
      display: flex;
      flex-direction: column;
      height: 100vh;
      overflow: hidden;
    }
    header {
      background: var(--sidebar-bg);
      border-bottom: 1px solid var(--border);
      padding: 12px 20px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-shrink: 0;
    }
    .header-title {
      display: flex;
      align-items: center;
      gap: 12px;
      font-size: 17px;
      font-weight: 800;
    }
    .header-badge {
      font-size: 11px;
      padding: 3px 8px;
      border-radius: 6px;
      background: rgba(16, 185, 129, 0.15);
      color: var(--success);
      border: 1px solid rgba(16, 185, 129, 0.3);
      font-weight: 700;
    }
    .main-layout {
      display: flex;
      flex: 1;
      overflow: hidden;
    }
    sidebar {
      width: 290px;
      background: var(--sidebar-bg);
      border-right: 1px solid var(--border);
      display: flex;
      flex-direction: column;
      flex-shrink: 0;
    }
    .sidebar-header {
      padding: 14px 16px;
      border-bottom: 1px solid var(--border);
    }
    .search-box {
      width: 100%;
      padding: 8px 12px;
      background: var(--bg);
      border: 1px solid var(--border);
      color: var(--text);
      border-radius: 6px;
      font-size: 13px;
      outline: none;
    }
    .search-box:focus { border-color: var(--accent); }
    .table-list {
      flex: 1;
      overflow-y: auto;
      padding: 8px;
    }
    .table-group-title {
      font-size: 10.5px;
      font-weight: 800;
      color: var(--text-muted);
      text-transform: uppercase;
      letter-spacing: 0.5px;
      padding: 10px 8px 4px 8px;
    }
    .table-btn {
      width: 100%;
      text-align: left;
      padding: 8px 10px;
      border-radius: 6px;
      background: transparent;
      border: 1px solid transparent;
      color: var(--text);
      font-size: 13px;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 2px;
      transition: background 0.15s;
    }
    .table-btn:hover { background: rgba(255, 255, 255, 0.05); }
    .table-btn.active {
      background: rgba(59, 130, 246, 0.15);
      border-color: rgba(59, 130, 246, 0.4);
      color: var(--accent);
      font-weight: 700;
    }
    .table-count {
      font-size: 11px;
      padding: 1px 6px;
      border-radius: 10px;
      background: rgba(255, 255, 255, 0.08);
      color: var(--text-muted);
    }
    .table-btn.active .table-count {
      background: rgba(59, 130, 246, 0.3);
      color: var(--text);
    }
    .content-area {
      flex: 1;
      display: flex;
      flex-direction: column;
      overflow: hidden;
      background: var(--bg);
    }
    .content-header {
      padding: 14px 20px;
      border-bottom: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-shrink: 0;
      background: var(--sidebar-bg);
    }
    .nav-tabs {
      display: flex;
      gap: 6px;
    }
    .tab-btn {
      padding: 6px 14px;
      background: transparent;
      border: 1px solid var(--border);
      color: var(--text-muted);
      border-radius: 6px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
    }
    .tab-btn.active {
      background: var(--accent);
      border-color: var(--accent);
      color: #fff;
    }
    .tab-view {
      flex: 1;
      display: none;
      flex-direction: column;
      overflow: hidden;
      padding: 20px;
    }
    .tab-view.active { display: flex; }
    
    /* Browse Data View */
    .table-container {
      flex: 1;
      overflow: auto;
      border: 1px solid var(--border);
      border-radius: 8px;
      background: var(--card-bg);
    }
    table {
      width: 100%;
      border-collapse: collapse;
      font-size: 13px;
      text-align: left;
    }
    th {
      background: #0f172a;
      position: sticky;
      top: 0;
      padding: 10px 14px;
      font-weight: 700;
      color: var(--text-muted);
      border-bottom: 1px solid var(--border);
      white-space: nowrap;
      z-index: 10;
    }
    td {
      padding: 8px 14px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.05);
      white-space: nowrap;
      font-family: var(--font-mono);
      font-size: 12.5px;
    }
    tr:hover td { background: rgba(255, 255, 255, 0.02); }
    .null-val { color: #64748b; font-style: italic; }
    .bool-val { color: #38bdf8; font-weight: 600; }
    
    /* Query Runner View */
    .query-box-container {
      margin-bottom: 16px;
    }
    .query-textarea {
      width: 100%;
      height: 120px;
      background: #0f172a;
      border: 1px solid var(--border);
      color: #38bdf8;
      border-radius: 8px;
      padding: 12px;
      font-family: var(--font-mono);
      font-size: 13.5px;
      outline: none;
      resize: vertical;
    }
    .query-textarea:focus { border-color: var(--accent); }
    .query-actions {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-top: 10px;
      flex-wrap: wrap;
      gap: 10px;
    }
    .sample-queries {
      display: flex;
      gap: 6px;
      flex-wrap: wrap;
    }
    .sample-btn {
      font-size: 11.5px;
      padding: 4px 10px;
      border-radius: 6px;
      background: rgba(255, 255, 255, 0.06);
      border: 1px solid var(--border);
      color: var(--text-muted);
      cursor: pointer;
    }
    .sample-btn:hover { background: rgba(255, 255, 255, 0.12); color: var(--text); }
    .run-btn {
      background: var(--accent);
      color: #fff;
      border: none;
      padding: 8px 18px;
      border-radius: 6px;
      font-weight: 700;
      font-size: 13px;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 6px;
    }
    .run-btn:hover { background: var(--accent-hover); }
    .schema-code {
      background: #0f172a;
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 16px;
      font-family: var(--font-mono);
      font-size: 13px;
      color: #a5f3fc;
      overflow-x: auto;
      white-space: pre-wrap;
      line-height: 1.5;
    }
    .status-bar {
      padding: 8px 20px;
      background: var(--sidebar-bg);
      border-top: 1px solid var(--border);
      font-size: 12px;
      color: var(--text-muted);
      display: flex;
      justify-content: space-between;
      flex-shrink: 0;
    }
  </style>
</head>
<body>
  <header>
    <div class="header-title">
      <span>🗄️ Sports Complex Management System — SQL Database Visualizer</span>
      <span class="header-badge">● SQLite Live Connection</span>
    </div>
    <div style="font-size: 12px; color: var(--text-muted);">
      Host: <strong>localhost:8080</strong> | Target: <strong>db.sqlite3</strong>
    </div>
  </header>

  <div class="main-layout">
    <sidebar>
      <div class="sidebar-header">
        <input type="text" id="search-tables" class="search-box" placeholder="🔍 Filter tables..." oninput="filterTables()">
      </div>
      <div class="table-list" id="tables-container">
        <!-- Tables loaded via JS -->
      </div>
    </sidebar>

    <div class="content-area">
      <div class="content-header">
        <div>
          <h2 id="current-table-title" style="font-size: 18px; font-weight: 800;">api_playerdetail</h2>
          <span id="current-table-meta" style="font-size: 12px; color: var(--text-muted);">Loading table info...</span>
        </div>
        <div class="nav-tabs">
          <button class="tab-btn active" onclick="switchTab('browse')">📋 Browse Data</button>
          <button class="tab-btn" onclick="switchTab('schema')">📐 Schema & DDL</button>
          <button class="tab-btn" onclick="switchTab('query')">⚡ Execute SQL</button>
        </div>
      </div>

      <!-- TAB 1: BROWSE DATA -->
      <div id="view-browse" class="tab-view active">
        <div class="table-container" id="browse-table-box">
          <table id="data-table">
            <thead id="data-thead"></thead>
            <tbody id="data-tbody"></tbody>
          </table>
        </div>
      </div>

      <!-- TAB 2: SCHEMA -->
      <div id="view-schema" class="tab-view">
        <div style="font-size: 14px; font-weight: 700; margin-bottom: 10px;">Table DDL Definition:</div>
        <pre id="schema-display" class="schema-code">Loading schema...</pre>
      </div>

      <!-- TAB 3: QUERY RUNNER -->
      <div id="view-query" class="tab-view">
        <div class="query-box-container">
          <textarea id="sql-query-input" class="query-textarea" placeholder="Enter SQL Query (e.g. SELECT * FROM api_team;)"></textarea>
          <div class="query-actions">
            <div class="sample-queries">
              <span style="font-size: 11.5px; color: var(--text-muted); align-self: center;">Quick Samples:</span>
              <button class="sample-btn" onclick="setQuery('SELECT * FROM api_match;')">Matches</button>
              <button class="sample-btn" onclick="setQuery('SELECT * FROM api_playerdetail;')">Players</button>
              <button class="sample-btn" onclick="setQuery('SELECT * FROM api_team;')">Teams</button>
              <button class="sample-btn" onclick="setQuery('SELECT id, username, email FROM auth_user;')">Users</button>
              <button class="sample-btn" onclick="setQuery('SELECT * FROM api_attendance;')">Attendance</button>
            </div>
            <button class="run-btn" onclick="executeCustomQuery()">▶ Execute Query (Ctrl+Enter)</button>
          </div>
        </div>

        <div class="table-container" style="flex: 1;" id="query-result-box">
          <table id="query-table">
            <thead id="query-thead"></thead>
            <tbody id="query-tbody"></tbody>
          </table>
        </div>
      </div>

      <div class="status-bar">
        <span id="status-left">Ready</span>
        <span id="status-right">Database: SQLite 3</span>
      </div>
    </div>
  </div>

  <script>
    let allTables = [];
    let currentTable = '';
    let currentActiveTab = 'browse';

    async function init() {
      try {
        const res = await fetch('/api/tables');
        const data = await res.json();
        allTables = data.tables;
        renderSidebar(allTables);
        if (allTables.length > 0) {
          const defaultTbl = allTables.find(t => t.name === 'api_playerdetail') || allTables[0];
          selectTable(defaultTbl.name);
        }
      } catch (err) {
        document.getElementById('status-left').innerText = 'Error loading tables: ' + err;
      }
    }

    function renderSidebar(tables) {
      const container = document.getElementById('tables-container');
      container.innerHTML = '';

      const groups = {
        'Sports & Tournament Core': tables.filter(t => t.name.startsWith('api_')),
        'Authentication & Users': tables.filter(t => t.name.startsWith('auth_')),
        'Django System': tables.filter(t => !t.name.startsWith('api_') && !t.name.startsWith('auth_')),
      };

      for (const [groupTitle, groupTables] of Object.entries(groups)) {
        if (groupTables.length === 0) continue;
        const gTitle = document.createElement('div');
        gTitle.className = 'table-group-title';
        gTitle.innerText = groupTitle;
        container.appendChild(gTitle);

        groupTables.forEach(t => {
          const btn = document.createElement('button');
          btn.className = 'table-btn ' + (t.name === currentTable ? 'active' : '');
          btn.onclick = () => selectTable(t.name);
          btn.innerHTML = `<span>${t.name}</span><span class="table-count">${t.count}</span>`;
          btn.setAttribute('data-name', t.name);
          container.appendChild(btn);
        });
      }
    }

    function filterTables() {
      const q = document.getElementById('search-tables').value.toLowerCase();
      const filtered = allTables.filter(t => t.name.toLowerCase().includes(q));
      renderSidebar(filtered);
    }

    async function selectTable(tblName) {
      currentTable = tblName;
      document.querySelectorAll('.table-btn').forEach(btn => {
        btn.classList.toggle('active', btn.getAttribute('data-name') === tblName);
      });
      document.getElementById('current-table-title').innerText = tblName;
      document.getElementById('sql-query-input').value = `SELECT * FROM ${tblName} LIMIT 50;`;

      loadTableData(tblName);
      loadTableSchema(tblName);
    }

    async function loadTableData(tblName) {
      document.getElementById('status-left').innerText = `Loading data for ${tblName}...`;
      try {
        const res = await fetch(`/api/table/${tblName}`);
        const data = await res.json();
        
        document.getElementById('current-table-meta').innerText = `${data.count} total records | Showing first ${data.rows.length} rows`;
        renderTableGrid(data.columns, data.rows, 'data-thead', 'data-tbody');
        document.getElementById('status-left').innerText = `Loaded ${data.rows.length} rows from [${tblName}]`;
      } catch (e) {
        document.getElementById('status-left').innerText = `Error: ${e.message}`;
      }
    }

    async function loadTableSchema(tblName) {
      try {
        const res = await fetch(`/api/schema/${tblName}`);
        const data = await res.json();
        document.getElementById('schema-display').innerText = data.sql || '-- No schema DDL available';
      } catch (e) {
        document.getElementById('schema-display').innerText = `Error: ${e.message}`;
      }
    }

    function renderTableGrid(columns, rows, theadId, tbodyId) {
      const thead = document.getElementById(theadId);
      const tbody = document.getElementById(tbodyId);
      thead.innerHTML = '';
      tbody.innerHTML = '';

      if (!columns || columns.length === 0) {
        thead.innerHTML = '<tr><th>No Columns</th></tr>';
        tbody.innerHTML = '<tr><td style="padding: 20px; color: var(--text-muted);">Table is empty.</td></tr>';
        return;
      }

      const trHead = document.createElement('tr');
      const thIndex = document.createElement('th');
      thIndex.innerText = '#';
      thIndex.style.width = '40px';
      trHead.appendChild(thIndex);

      columns.forEach(col => {
        const th = document.createElement('th');
        th.innerText = col;
        trHead.appendChild(th);
      });
      thead.appendChild(trHead);

      rows.forEach((row, idx) => {
        const tr = document.createElement('tr');
        const tdIdx = document.createElement('td');
        tdIdx.innerText = idx + 1;
        tdIdx.style.color = '#64748b';
        tr.appendChild(tdIdx);

        columns.forEach(col => {
          const td = document.createElement('td');
          const val = row[col];
          if (val === null || val === undefined) {
            td.innerHTML = '<span class="null-val">NULL</span>';
          } else if (typeof val === 'boolean') {
            td.innerHTML = `<span class="bool-val">${val ? 'TRUE' : 'FALSE'}</span>`;
          } else {
            td.innerText = String(val);
          }
          tr.appendChild(td);
        });
        tbody.appendChild(tr);
      });
    }

    function switchTab(tabId) {
      currentActiveTab = tabId;
      document.querySelectorAll('.tab-btn').forEach((btn, idx) => {
        const tabs = ['browse', 'schema', 'query'];
        btn.classList.toggle('active', tabs[idx] === tabId);
      });
      document.querySelectorAll('.tab-view').forEach(view => {
        view.classList.toggle('active', view.id === `view-${tabId}`);
      });
    }

    function setQuery(sql) {
      document.getElementById('sql-query-input').value = sql;
      executeCustomQuery();
    }

    async function executeCustomQuery() {
      const q = document.getElementById('sql-query-input').value.trim();
      if (!q) return;

      document.getElementById('status-left').innerText = 'Executing query...';
      const startTime = performance.now();
      try {
        const res = await fetch('/api/query', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ query: q })
        });
        const data = await res.json();
        const duration = (performance.now() - startTime).toFixed(1);

        if (data.error) {
          alert('SQL Error: ' + data.error);
          document.getElementById('status-left').innerText = `SQL Error: ${data.error}`;
          return;
        }

        renderTableGrid(data.columns, data.rows, 'query-thead', 'query-tbody');
        document.getElementById('status-left').innerText = `Query executed in ${duration}ms (${data.rows.length} rows returned)`;
      } catch (err) {
        alert('Query failed: ' + err.message);
      }
    }

    document.getElementById('sql-query-input').addEventListener('keydown', (e) => {
      if (e.ctrlKey && e.key === 'Enter') {
        executeCustomQuery();
      }
    });

    window.onload = init;
  </script>
</body>
</html>
"""

class SQLViewerHandler(http.server.BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        # Silence routine access logs for clean console
        pass

    def send_json(self, data, status=200):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        if path in ("/", "/index.html"):
            body = HTML_PAGE.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if path == "/api/tables":
            try:
                conn = get_db()
                cur = conn.cursor()
                cur.execute("""
                    SELECT name FROM sqlite_master 
                    WHERE type='table' AND name NOT LIKE 'sqlite_%' AND name NOT LIKE 'django_session'
                    ORDER BY 
                        CASE WHEN name LIKE 'api_%' THEN 1 WHEN name LIKE 'auth_%' THEN 2 ELSE 3 END,
                        name
                """)
                tables = []
                for r in cur.fetchall():
                    name = r[0]
                    try:
                        cnt = cur.execute(f'SELECT COUNT(*) FROM "{name}"').fetchone()[0]
                    except Exception:
                        cnt = 0
                    tables.append({"name": name, "count": cnt})
                conn.close()
                self.send_json({"tables": tables})
            except Exception as e:
                self.send_json({"error": str(e)}, 500)
            return

        if path.startswith("/api/table/"):
            table_name = path.replace("/api/table/", "").strip()
            try:
                conn = get_db()
                cur = conn.cursor()
                cur.execute(f'SELECT COUNT(*) FROM "{table_name}"')
                total_count = cur.fetchone()[0]

                cur.execute(f'SELECT * FROM "{table_name}" LIMIT 100')
                rows = cur.fetchall()
                columns = [desc[0] for desc in cur.description] if cur.description else []
                row_dicts = [dict(r) for r in rows]
                conn.close()
                self.send_json({"table": table_name, "count": total_count, "columns": columns, "rows": row_dicts})
            except Exception as e:
                self.send_json({"error": str(e)}, 500)
            return

        if path.startswith("/api/schema/"):
            table_name = path.replace("/api/schema/", "").strip()
            try:
                conn = get_db()
                cur = conn.cursor()
                cur.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name=?", (table_name,))
                row = cur.fetchone()
                sql = row[0] if row else ""
                conn.close()
                self.send_json({"table": table_name, "sql": sql})
            except Exception as e:
                self.send_json({"error": str(e)}, 500)
            return

        self.send_response(404)
        self.end_headers()

    def do_POST(self):
        if self.path == "/api/query":
            try:
                length = int(self.headers.get("Content-Length", 0))
                body = self.rfile.read(length).decode("utf-8")
                payload = json.loads(body)
                query = payload.get("query", "").strip()

                conn = get_db()
                cur = conn.cursor()
                cur.execute(query)
                q_upper = query.upper()
                if q_upper.startswith("SELECT") or q_upper.startswith("PRAGMA") or q_upper.startswith("EXPLAIN"):
                    rows = cur.fetchall()
                    columns = [desc[0] for desc in cur.description] if cur.description else []
                    row_dicts = [dict(r) for r in rows[:100]]
                    conn.close()
                    self.send_json({"columns": columns, "rows": row_dicts, "total": len(rows)})
                else:
                    conn.commit()
                    conn.close()
                    self.send_json({"columns": ["Status", "Rows Affected"], "rows": [{"Status": "Success", "Rows Affected": cur.rowcount}], "total": 1})
            except Exception as e:
                self.send_json({"error": str(e)}, 400)
            return

        self.send_response(404)
        self.end_headers()

def main():
    print("=" * 70)
    print("  SPORTS COMPLEX MANAGEMENT SYSTEM — WEB SQL DATABASE VIEWER")
    print("=" * 70)
    print(f"[*] Target SQLite Database: {DB_PATH}")
    print(f"[*] Starting local server on http://localhost:{PORT}")
    print("=" * 70)
    print(f"  -> Open browser at: http://localhost:{PORT}")
    print("  Press Ctrl+C to stop the viewer.")
    print("=" * 70)

    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("0.0.0.0", PORT), SQLViewerHandler) as httpd:
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down SQL Web Viewer. Goodbye!")

if __name__ == "__main__":
    main()
