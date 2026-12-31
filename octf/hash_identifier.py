from __future__ import annotations

import string

from .colors import C, color
from .helpers import export_result, print_header

HASH_LENGTHS = {
    8:   [("CRC-32",       "Checksum")],
    32:  [("MD5",          "Very weak"), ("NTLM", "Windows hash"), ("MD4", "Legacy")],
    40:  [("SHA-1",        "Weak — avoid"), ("MySQL 4.1+", "Legacy")],
    48:  [("Tiger-192",    "Uncommon")],
    56:  [("SHA-224",      "Uncommon")],
    64:  [("SHA-256",      "Recommended"), ("Blake2s-256", "Modern")],
    96:  [("SHA-384",      "Strong")],
    128: [("SHA-512",      "Very strong"), ("Whirlpool", "Uncommon")],
    60:  [("bcrypt",       "Strong — password hash")],
}


HASH_PREFIXES = [
    ("$2a$",          "bcrypt",          "Strong password hash"),
    ("$2b$",          "bcrypt",          "Strong password hash"),
    ("$1$",           "MD5-crypt",       "Linux MD5 shadow"),
    ("$5$",           "SHA-256-crypt",   "Linux SHA-256 shadow"),
    ("$6$",           "SHA-512-crypt",   "Linux SHA-512 shadow"),
    ("$apr1$",        "Apache MD5",      "Apache .htpasswd"),
    ("pbkdf2_sha256$","Django PBKDF2",   "Django default hash"),
    ("sha1$",         "Django SHA-1",    "Django legacy hash"),
]


def module_hash_id():
    print_header("Hash Identifier")
    try:
        hash_val = input(color("[»] Paste hash: ", C.CYAN)).strip()
    except (EOFError, KeyboardInterrupt):
        return
    if not hash_val: return
    print()
    print(color("─" * 60, C.CYAN))
    display = hash_val[:64] + ('...' if len(hash_val) > 64 else '')
    print(f"  {color('Hash    :', C.CYAN)} {color(display, C.YELLOW)}")
    print(f"  {color('Length  :', C.CYAN)} {color(str(len(hash_val)), C.WHITE)} chars")
    print()

    matched = False
    for prefix, name, note in HASH_PREFIXES:
        if hash_val.startswith(prefix):
            print(f"  {color('[✔] MATCH :', C.GREEN)} {color(name, C.WHITE + C.BOLD)}")
            print(f"  {color('    Note  :', C.CYAN)} {color(note, C.DIM)}")
            matched = True
            export_result({"module": "HashID", "hash": hash_val, "identified": name}, "octf_hashid")
            break

    if not matched:
        is_hex = all(c in string.hexdigits for c in hash_val)
        print(f"  {color('Format  :', C.CYAN)} {color('Hexadecimal' if is_hex else 'Non-hex', C.WHITE)}")
        print()
        found = HASH_LENGTHS.get(len(hash_val), [])
        if found:
            print(color("  Possible types:", C.CYAN + C.BOLD))
            for name, note in found:
                print(f"  {color('[✔]', C.GREEN)} {color(name, C.WHITE + C.BOLD):<24} {color(note, C.DIM)}")
            export_result({"module": "HashID", "hash": hash_val,
                           "possible": [n for n, _ in found]}, "octf_hashid")
        else:
            print(color("  [?] Unknown — not in database", C.YELLOW))
            print(color("  [*] Try: hashcat --identify or haiti tool", C.DIM))
    print(color("─" * 60, C.CYAN))
