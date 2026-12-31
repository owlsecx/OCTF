from __future__ import annotations

from .interrupt import single_interrupt
import argparse
import hashlib

from .morse_code import MORSE
from .hash_identifier import HASH_LENGTHS, HASH_PREFIXES
from .colors import C, color
from .main_menu import main_menu

def build_parser():
    p = argparse.ArgumentParser(
        prog="OCTF",
        description="OCTF v2.0.0 — CTF Swiss Knife (encode/decode/analysis/brute-force)",
    )
    p.add_argument("--version", action="version", version="OCTF 2.0.0")
    p.add_argument("--demo", action="store_true",
                   help="Run a safe offline demo (ROT13 + hash ID + Morse)")
    p.add_argument("--rot", metavar="TEXT", help="Show all ROT rotations for TEXT and exit")
    p.add_argument("--hashid", metavar="HASH", help="Identify hash type and exit")
    p.add_argument("--morse", metavar="TEXT", help="Morse-encode TEXT and exit")
    return p


def run_demo():
    print(color("[*] OCTF offline demo", C.CYAN))
    sample = "Uryyb Jbeyq"
    print(color("  ROT13 decode of 'Uryyb Jbeyq':", C.DIM))
    res = []
    for ch in sample:
        if ch.isascii() and ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            res.append(chr((ord(ch) - base + 13) % 26 + base))
        else:
            res.append(ch)
    print(color(f"  → {''.join(res)}", C.GREEN))
    h = hashlib.md5(b"flag{demo}").hexdigest()
    print(color(f"  Hash ID of MD5(flag{{demo}}): {h} → MD5/NTLM (32 hex)", C.GREEN))
    morse = " ".join(MORSE.get(c, "?") for c in "CTF")
    print(color(f"  Morse(CTF): {morse}", C.GREEN))
    print(color("[✔] Demo complete — no network used.", C.GREEN))


def main():
    single_interrupt()
    args = build_parser().parse_args()
    if args.demo:
        run_demo(); return
    if args.rot is not None:
        text = args.rot
        for shift in range(1, 26):
            res = []
            for ch in text:
                if ch.isascii() and ch.isalpha():
                    base = ord('A') if ch.isupper() else ord('a')
                    res.append(chr((ord(ch) - base + shift) % 26 + base))
                else:
                    res.append(ch)
            print(f"ROT{shift:02d}: {''.join(res)}")
        return
    if args.hashid is not None:
        hv = args.hashid.strip()
        print(f"Length: {len(hv)}")
        for prefix, name, note in HASH_PREFIXES:
            if hv.startswith(prefix):
                print(f"Match: {name} — {note}"); return
        found = HASH_LENGTHS.get(len(hv), [])
        if found:
            for name, note in found:
                print(f"Possible: {name} — {note}")
        else:
            print("Unknown hash type")
        return
    if args.morse is not None:
        print(" ".join(MORSE.get(c.upper(), "?") for c in args.morse))
        return
    try:
        main_menu()
    except (KeyboardInterrupt, EOFError):
        print()
