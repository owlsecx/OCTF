from __future__ import annotations

import sys

from .morse_code import module_morse
from .multi_byte_xor import module_xor_multi
from .vigenere_keylength import module_vigenere_kl
from .atbash_bacon import module_atbash_bacon
from .base_encodings import module_base_encodings
from .frequency_analysis import module_frequency
from .magic_bytes import module_magic_bytes
from .jwt_decoder import module_jwt
from .url_html import module_url_html
from .hex_string_binary import module_converter
from .rot_brute_force import module_rot_brute
from .hash_identifier import module_hash_id
from .xor_brute_force import module_xor_brute
from .banner import banner
from .colors import C, color
from .help import show_help
from .helpers import clear, pause

MODULES = [
    ("Base Encodings",     "16/32/64/85/91 + Auto-Decode",         module_base_encodings),
    ("Frequency Analysis", "Letter freq + IC score",                module_frequency),
    ("Magic Bytes",        "File signature identifier",             module_magic_bytes),
    ("JWT Decoder",        "Decode JWT header & payload",           module_jwt),
    ("URL / HTML",         "Encode/Decode URL and HTML",            module_url_html),
    ("Hex↔String↔Binary",  "Convert between formats",              module_converter),
    ("ROT Brute Force",    "Try all 25 ROT rotations",              module_rot_brute),
    ("Hash Identifier",    "Identify hash type by length/pattern",  module_hash_id),
    ("XOR Brute Force",    "Single-byte XOR key finder",            module_xor_brute),
    ("Morse Code",         "Morse encode / decode",                 module_morse),
    ("Multi-Byte XOR",     "Repeating-key XOR + crib brute",        module_xor_multi),
    ("Vigenère KeyLen",    "IC + Kasiski key-length estimate",      module_vigenere_kl),
    ("Atbash / Bacon",     "Classical Atbash & Bacon ciphers",      module_atbash_bacon),
]


def main_menu():
    while True:
        clear()
        banner()
        print(color("  ── Encoding & Analysis ──────────────────────────────", C.DIM))
        for i, (name, desc, _) in enumerate(MODULES[:6], 1):
            print(f"  {color(f'[{i}]', C.GREEN)} {color(name, C.WHITE):<22} {color('─ '+desc, C.DIM)}")
        print()
        print(color("  ── Brute Force & Classical ───────────────────────────", C.DIM))
        for i, (name, desc, _) in enumerate(MODULES[6:], 7):
            print(f"  {color(f'[{i}]', C.ORANGE)} {color(name, C.WHITE):<22} {color('─ '+desc, C.DIM)}")
        print()
        print(color("  [H]", C.YELLOW) + color("  Help     ", C.WHITE) + color("─ Usage & notes", C.DIM))
        print(color("  [0]", C.RED)    + color("  Exit", C.WHITE))
        print()
        print(color("─" * 60, C.CYAN))
        print(color("  ⚑ OCrypt · OClassic · OSteg · OCTF — owlsec.org", C.DIM + C.CYAN))
        print()

        try:
            choice = input(color("[»] Select module: ", C.YELLOW)).strip().upper()
        except (EOFError, KeyboardInterrupt):
            print(color("\n\n[!] Interrupted by user. Exiting...\n", C.YELLOW))
            sys.exit(0)

        if choice == "0":
            print(color("\n[✔] Goodbye! — owlsec.org\n", C.GREEN))
            sys.exit(0)
        elif choice == "H":
            clear(); banner(); show_help(); pause()
        else:
            try:
                idx = int(choice) - 1
                if 0 <= idx < len(MODULES):
                    clear()
                    MODULES[idx][2]()
                    pause()
                else:
                    print(color("[✘] Invalid option.", C.RED)); pause()
            except ValueError:
                print(color("[✘] Invalid option. Type H for help.", C.RED)); pause()
