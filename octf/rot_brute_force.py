from __future__ import annotations

from .colors import C, color
from .helpers import export_result, get_text, print_header

def module_rot_brute():
    print_header("ROT Brute Force — All 25 Rotations")
    text = get_text()
    if not text: return
    print()
    print(color(f"  {'ROT':<8} {'Result'}", C.DIM))
    print(color("─" * 60, C.CYAN))
    results = {}
    COMMON  = {"the","and","for","that","this","with","from","have","are","was","flag","ctf"}
    for shift in range(1, 26):
        res = []
        for ch in text:
            if ch.isascii() and ch.isalpha():
                base = ord('A') if ch.isupper() else ord('a')
                res.append(chr((ord(ch) - base + shift) % 26 + base))
            else:
                res.append(ch)
        res_str = "".join(res)
        results[f"ROT{shift}"] = res_str
        marker = color("  ← ROT13", C.CYAN + C.DIM) if shift == 13 else ""
        words  = res_str.lower().split()
        if any(w in words for w in COMMON):
            marker = color("  ◀ possible plaintext!", C.YELLOW + C.BOLD)
        print(f"  {color(f'ROT{shift}:', C.CYAN):<12} {color(res_str, C.WHITE)}{marker}")
    print()
    export_result({"module": "ROT-BruteForce", "input": text, **results}, "octf_rot")
