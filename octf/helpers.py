from __future__ import annotations

import json
import os
import re
from datetime import datetime

from .colors import C, color

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def pause():
    input(color("\n[↩] Press Enter to return to main menu...", C.YELLOW))


def print_header(title):
    print()
    print(color("─" * 60, C.CYAN))
    print(color(f"  {title}", C.BOLD + C.CYAN))
    print(color("─" * 60, C.CYAN))


def get_stamp():
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def get_text():
    try:
        t = input(color("[»] Input: ", C.CYAN)).strip()
    except (EOFError, KeyboardInterrupt):
        return None
    return t if t else None


def print_result(module, mode, original, result, extra_fields=None):
    print()
    print(color("─" * 60, C.CYAN))
    print(f"  {color('Module    :', C.CYAN)} {color(module, C.WHITE)}")
    print(f"  {color('Mode      :', C.CYAN)} {color(mode, C.WHITE)}")
    if extra_fields:
        for k, v in extra_fields.items():
            print(f"  {color(k+' :', C.CYAN)} {color(str(v), C.DIM)}")
    orig_str = str(original)
    print(f"  {color('Input     :', C.CYAN)} {color(orig_str[:80] + ('...' if len(orig_str) > 80 else ''), C.YELLOW)}")
    print(f"  {color('Output    :', C.CYAN)}")
    print(color(f"\n  {result}\n", C.GREEN + C.BOLD))
    print(color("─" * 60, C.CYAN))


def _safe_out_name(prefix: str, ext: str) -> str:
    """Sanitise export filenames — no path separators or traversal."""
    safe = re.sub(r"[^A-Za-z0-9_\-]", "_", prefix)[:64]
    return f"{safe}_{get_stamp()}.{ext}"


def export_result(data, prefix="octf"):
    print()
    try:
        choice = input(color("[?] Export? [J]SON / [T]XT / [L]og / [N]o: ", C.YELLOW)).strip().upper()
    except (EOFError, KeyboardInterrupt):
        return
    if choice == "J":
        fname = _safe_out_name(prefix, "json")
        try:
            with open(fname, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            print(color(f"[✔] JSON saved: {fname}", C.GREEN))
        except OSError as e:
            print(color(f"[✘] Could not save: {e}", C.RED))
    elif choice == "T":
        fname = _safe_out_name(prefix, "txt")
        try:
            with open(fname, "w", encoding="utf-8") as f:
                for k, v in data.items():
                    f.write(f"{k}: {v}\n")
            print(color(f"[✔] TXT saved: {fname}", C.GREEN))
        except OSError as e:
            print(color(f"[✘] Could not save: {e}", C.RED))
    elif choice == "L":
        try:
            with open("octf_log.txt", "a", encoding="utf-8") as f:
                stamp2 = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
                f.write(f"{stamp2}\n")
                for k, v in data.items():
                    f.write(f"{k}: {v}\n")
                f.write("─" * 60 + "\n\n")
            print(color("[✔] Logged to octf_log.txt", C.GREEN))
        except OSError as e:
            print(color(f"[✘] Could not log: {e}", C.RED))
