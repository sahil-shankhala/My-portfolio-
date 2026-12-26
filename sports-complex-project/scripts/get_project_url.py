# -*- coding: utf-8 -*-
"""
Sports Complex Management System - Web Portal URL Resolver
Produces clear, clickable URLs for localhost and LAN/Mobile access.
"""
import os
import sys
import socket
import urllib.request
import webbrowser

def get_lan_ip():
    """Dynamically get the primary local LAN IP address."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.settimeout(1.5)
        # Does not actually send data, just finds routing interface
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        try:
            return socket.gethostbyname(socket.gethostname())
        except Exception:
            return "192.168.1.87"

def check_service(url, timeout=1.5):
    """Check if an HTTP service is responding."""
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'SCMS-URL-Launcher'})
        with urllib.request.urlopen(req, timeout=timeout) as response:
            return response.status in (200, 301, 302, 404)
    except Exception:
        return False

def main():
    # Force utf-8 encoding on Windows console
    if sys.platform == 'win32':
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except Exception:
            pass

    lan_ip = get_lan_ip()
    local_web_url = "http://localhost:5173/"
    network_web_url = f"http://{lan_ip}:5173/"
    backend_api_url = "http://localhost:8000/api/"
    backend_admin_url = "http://localhost:8000/admin/"

    frontend_online = check_service("http://localhost:5173/")
    backend_online = check_service("http://localhost:8000/api/dashboard-stats/")

    print("")
    print("=" * 72)
    print("       SPORTS COMPLEX MANAGEMENT SYSTEM - WEB PORTAL URLS")
    print("=" * 72)
    print("")
    print("  [1] PRIMARY WEB PAGE URL (PC / Laptop):")
    print(f"      👉  {local_web_url}")
    print("")
    print("  [2] MOBILE PHONE / LAN ACCESS URL (Same Wi-Fi or Hotspot):")
    print(f"      👉  {network_web_url}")
    print("")
    print("  [3] DJANGO REST BACKEND API:")
    print(f"      👉  {backend_api_url}")
    print("")
    print("  [4] DJANGO ADMIN PANEL:")
    print(f"      👉  {backend_admin_url}  (User: admin | Pass: admin123)")
    print("")
    print("-" * 72)
    print("  SERVER STATUS CHECK:")
    fe_status = "ONLINE (Active)" if frontend_online else "OFFLINE (Start with run_frontend.bat)"
    be_status = "ONLINE (Active)" if backend_online else "OFFLINE (Start with run_backend.bat)"
    print(f"    - Frontend Web Server (Port 5173): {fe_status}")
    print(f"    - Django Backend API  (Port 8000): {be_status}")
    print("-" * 72)
    print("")

    # Automatically copy primary URL to clipboard if tkinter / pywin32 available
    try:
        import subprocess
        process = subprocess.Popen('clip', stdin=subprocess.PIPE, shell=True)
        process.communicate(input=local_web_url.encode('utf-8'))
        print("  [OK] Localhost URL copied to your clipboard!")
    except Exception:
        pass

    # Ask if user wants to open the web page in browser right now
    print("")
    try:
        choice = input("  Open Web Page in browser right now? (Y/n, default Y): ").strip().lower()
        if choice in ('', 'y', 'yes'):
            print(f"  [+] Opening {local_web_url} in your default browser...")
            webbrowser.open(local_web_url)
    except Exception:
        # If running in non-interactive environment
        pass

    print("")
    print("=" * 72)
    try:
        input("  Press ENTER to exit...")
    except Exception:
        pass

if __name__ == '__main__':
    main()

