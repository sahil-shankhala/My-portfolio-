import os
import sys
import subprocess

def run_cmd(cmd):
    print(f"[*] Running: {' '.join(cmd)}")
    res = subprocess.run(cmd)
    if res.returncode != 0:
        print(f"[!] Warning: Command failed with exit code {res.returncode}")
    return res.returncode

def main():
    print("=" * 60)
    print(" Sports Complex Management System - Backend Docker Entrypoint")
    print("=" * 60)

    # 1. Run database migrations
    print("[1/3] Applying database migrations...")
    run_cmd([sys.executable, "manage.py", "migrate", "--noinput"])

    # 2. Check if DB needs initial seeding
    print("[2/3] Checking database records...")
    check_code = """
import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sports_backend.settings')
django.setup()
from django.contrib.auth.models import User
count = User.objects.count()
print(f'DB_USER_COUNT={count}')
exit(0 if count > 0 else 1)
"""
    check_res = subprocess.run([sys.executable, "-c", check_code], capture_output=True, text=True)
    needs_seed = check_res.returncode != 0 or os.getenv("FORCE_SEED", "0") == "1"

    if needs_seed:
        print("[*] Database is empty. Seeding initial data...")
        if os.path.exists("seed_data.py"):
            run_cmd([sys.executable, "seed_data.py"])
        if os.path.exists("seed_enhancements.py"):
            run_cmd([sys.executable, "seed_enhancements.py"])
        print("[✓] Initial demo data seeded successfully!")
    else:
        print("[✓] Existing database loaded with active records.")

    # 3. Start server
    server_mode = os.getenv("SERVER_MODE", "gunicorn").lower()
    port = os.getenv("PORT", "8000")
    print(f"[3/3] Starting backend server on 0.0.0.0:{port} (Mode: {server_mode})...")

    if server_mode == "dev" or os.getenv("DEBUG", "0") == "1":
        cmd = [sys.executable, "manage.py", "runserver", f"0.0.0.0:{port}"]
    else:
        cmd = [
            "gunicorn",
            "sports_backend.wsgi:application",
            "--bind", f"0.0.0.0:{port}",
            "--workers", os.getenv("WEB_CONCURRENCY", "3"),
            "--timeout", "120"
        ]

    # Execute and replace current process
    if os.name == 'posix':
        os.execvp(cmd[0], cmd)
    else:
        subprocess.run(cmd)

if __name__ == "__main__":
    main()
