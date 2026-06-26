"""
main.py — Central launcher for the Face Recognition Attendance System
Usage: python main.py
"""

import os
import sys
import csv
from datetime import datetime, timedelta
from database import (
    initialize_db, get_all_users, get_attendance_today,
    get_attendance_report, get_attendance_by_user,
    delete_user, update_user, log_event
)

# ── ANSI colour helpers ───────────────────────────────────────────────────────
R  = "\033[0m"
B  = "\033[1m"
DIM= "\033[2m"
CY = "\033[96m"
GN = "\033[92m"
YL = "\033[93m"
RD = "\033[91m"
MG = "\033[95m"
BL = "\033[94m"


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def banner():
    print(f"""{CY}{B}
  ███████╗██████╗ ███████╗    ███████╗██╗   ██╗███████╗████████╗███████╗███╗   ███╗
  ██╔════╝██╔══██╗██╔════╝    ██╔════╝╚██╗ ██╔╝██╔════╝╚══██╔══╝██╔════╝████╗ ████║
  █████╗  ██████╔╝███████╗    ███████╗ ╚████╔╝ ███████╗   ██║   █████╗  ██╔████╔██║
  ██╔══╝  ██╔══██╗╚════██║    ╚════██║  ╚██╔╝  ╚════██║   ██║   ██╔══╝  ██║╚██╔╝██║
  ██║     ██║  ██║███████║    ███████║   ██║   ███████║   ██║   ███████╗██║ ╚═╝ ██║
  ╚═╝     ╚═╝  ╚═╝╚══════╝    ╚══════╝   ╚═╝   ╚══════╝   ╚═╝   ╚══════╝╚═╝     ╚═╝
{R}{DIM}         Face Recognition Attendance System  ·  v2.0  ·  OpenCV + LBPH{R}
""")


def divider(title=""):
    width = 70
    if title:
        pad = (width - len(title) - 2) // 2
        print(f"{DIM}{'─'*pad} {B}{title}{R}{DIM} {'─'*(width-pad-len(title)-2)}{R}")
    else:
        print(f"{DIM}{'─'*width}{R}")


def fmt_table(headers: list[str], rows: list[list], col_widths: list[int]):
    header_line = "  ".join(f"{h:<{w}}" for h, w in zip(headers, col_widths))
    print(f"{B}{BL}{header_line}{R}")
    divider()
    for row in rows:
        line = "  ".join(f"{str(v):<{w}}" for v, w in zip(row, col_widths))
        print(f"  {line}")


# ── Sub-menus ─────────────────────────────────────────────────────────────────

def menu_register():
    from register import register_new_user
    register_new_user()
    input(f"\n{DIM}Press Enter to return …{R}")


def menu_train():
    from train import train
    train()
    input(f"\n{DIM}Press Enter to return …{R}")


def menu_recognize():
    from recognize import run_recognition
    run_recognition()


def menu_login():
    from login import login
    user = login()
    if user:
        log_event(user["id"], "console_login", "main.py menu")
    input(f"\n{DIM}Press Enter to return …{R}")


def menu_attendance():
    clear()
    banner()
    divider("TODAY'S ATTENDANCE")
    records = get_attendance_today()
    today   = datetime.now().strftime("%Y-%m-%d")
    print(f"\n  Date: {B}{today}{R}   Records: {B}{len(records)}{R}\n")
    if not records:
        print(f"  {YL}No attendance records yet for today.{R}")
    else:
        fmt_table(
            ["#", "Name", "ID", "Dept", "Time In", "Time Out", "Status", "Conf%"],
            [
                [i+1, r["name"], r["student_id"], r.get("department",""),
                 r.get("time_in","—"), r.get("time_out","—"),
                 r["status"].upper(), r.get("confidence","—")]
                for i, r in enumerate(records)
            ],
            [3, 22, 12, 14, 10, 10, 9, 6]
        )
    input(f"\n{DIM}Press Enter to return …{R}")


def menu_report():
    clear()
    banner()
    divider("ATTENDANCE REPORT")
    print(f"\n  {DIM}Leave blank for last 7 days.{R}")
    s = input("  Start date [YYYY-MM-DD]: ").strip()
    e = input("  End date   [YYYY-MM-DD]: ").strip()

    if not s:
        s = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
    if not e:
        e = datetime.now().strftime("%Y-%m-%d")

    records = get_attendance_report(s, e)
    print(f"\n  Period: {B}{s}{R} → {B}{e}{R}   Records: {B}{len(records)}{R}\n")
    if not records:
        print(f"  {YL}No records found.{R}")
    else:
        fmt_table(
            ["Date", "Name", "ID", "Status", "In", "Out"],
            [[r["date"], r["name"], r["student_id"],
              r["status"].upper(), r.get("time_in","—"), r.get("time_out","—")]
             for r in records],
            [12, 22, 12, 9, 10, 10]
        )

    export = input(f"\n  {DIM}Export to CSV? [y/N]: {R}").strip().lower()
    if export == "y":
        fname = f"attendance/report_{s}_{e}.csv"
        os.makedirs("attendance", exist_ok=True)
        with open(fname, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=records[0].keys())
            w.writeheader(); w.writerows(records)
        print(f"  {GN}Saved: {fname}{R}")

    input(f"\n{DIM}Press Enter to return …{R}")


def menu_users():
    clear()
    banner()
    divider("REGISTERED USERS")
    users = get_all_users()
    print(f"\n  Total active users: {B}{len(users)}{R}\n")
    if not users:
        print(f"  {YL}No users registered yet.{R}")
    else:
        fmt_table(
            ["ID", "Name", "Student ID", "Dept", "Role", "Registered"],
            [[u["id"], u["name"], u["student_id"],
              u.get("department",""), u["role"], u["created_at"][:10]]
             for u in users],
            [4, 22, 14, 16, 9, 12]
        )

    print(f"\n  {DIM}[D] Delete user   [E] Edit user   [Enter] Back{R}")
    choice = input("  Choice: ").strip().upper()

    if choice == "D":
        uid = input("  Enter user DB-ID to deactivate: ").strip()
        if uid.isdigit():
            delete_user(int(uid))
            print(f"  {GN}User {uid} deactivated.{R}")
    elif choice == "E":
        uid = input("  Enter user DB-ID to edit: ").strip()
        if uid.isdigit():
            field = input("  Field to change (name/department/email/role): ").strip()
            value = input(f"  New value for '{field}': ").strip()
            if field and value:
                update_user(int(uid), **{field: value})
                print(f"  {GN}Updated {field} for user {uid}.{R}")

    input(f"\n{DIM}Press Enter to return …{R}")


def menu_system_info():
    clear()
    banner()
    divider("SYSTEM INFO")
    model_path = os.path.join("trainer", "lbph_model.yml")
    label_path = os.path.join("trainer", "label_map.pkl")
    db_path    = "frs_data.db"
    dataset_dir = "dataset"

    def file_size(p):
        try:    return f"{os.path.getsize(p) / 1024:.1f} KB"
        except: return "not found"

    def count_samples():
        total = 0
        if not os.path.isdir(dataset_dir):
            return 0
        for uid_dir in os.listdir(dataset_dir):
            p = os.path.join(dataset_dir, uid_dir)
            if os.path.isdir(p):
                total += len([f for f in os.listdir(p) if f.endswith(".jpg")])
        return total

    import cv2
    print(f"""
  {B}OpenCV version  :{R}  {cv2.__version__}
  {B}Python          :{R}  {sys.version.split()[0]}
  {B}Database        :{R}  {db_path}  ({file_size(db_path)})
  {B}LBPH model      :{R}  {model_path}  ({file_size(model_path)})
  {B}Label map       :{R}  {label_path}  ({file_size(label_path)})
  {B}Registered users:{R}  {len(get_all_users())}
  {B}Total samples   :{R}  {count_samples()}
  {B}Today records   :{R}  {len(get_attendance_today())}
""")
    input(f"{DIM}Press Enter to return …{R}")


# ── Main menu loop ────────────────────────────────────────────────────────────

MENU_ITEMS = [
    ("1", "Register New User",     menu_register),
    ("2", "Train / Update Model",  menu_train),
    ("3", "Start Recognition",     menu_recognize),
    ("4", "View Today's Attendance", menu_attendance),
    ("5", "Attendance Report",     menu_report),
    ("6", "Manage Users",          menu_users),
    ("7", "Face / Password Login", menu_login),
    ("8", "System Info",           menu_system_info),
    ("0", "Exit",                  None),
]


def main():
    initialize_db()
    while True:
        clear()
        banner()
        divider("MAIN MENU")
        print()
        for key, label, _ in MENU_ITEMS:
            color = RD if key == "0" else CY
            print(f"    {color}{B}[{key}]{R}  {label}")
        print()
        choice = input(f"  {B}→ Select option: {R}").strip()
        action = {k: fn for k, _, fn in MENU_ITEMS}.get(choice)

        if choice == "0":
            print(f"\n{GN}  Goodbye!{R}\n")
            sys.exit(0)
        elif action:
            action()
        else:
            print(f"\n  {RD}Invalid option.{R}")
            import time; time.sleep(1)


if __name__ == "__main__":
    main()
