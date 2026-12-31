from __future__ import annotations

from .colors import C, color
from .helpers import export_result, get_text, print_header

def module_xor_brute():
    print_header("XOR Brute Force — Single Byte Key")
    print(color("  [1] From hex string   [2] From raw text", C.WHITE))
    print(color("  [0] Back", C.RED))
    print()
    try:
        src = input(color("[»] Input type: ", C.YELLOW)).strip()
    except (EOFError, KeyboardInterrupt):
        return
    if src == "0": return
    if src not in ("1", "2"):
        print(color("[✘] Invalid choice. Enter 1 or 2.", C.RED)); return

    text = get_text()
    if not text: return

    try:
        data = bytes.fromhex(text.replace(" ", "")) if src == "1" else text.encode("latin1")
    except Exception as e:
        print(color(f"[✘] Parse error: {e}", C.RED)); return

    if len(data) == 0:
        print(color("[✘] Empty input.", C.RED)); return

    # Common byte patterns to detect (used as bytes for membership test)
    FLAG_PATTERNS = [b"flag", b"ctf{", b"CTF{", b"FLAG"]

    candidates = []
    for key in range(256):
        xored     = bytes(b ^ key for b in data)
        printable = sum(32 <= b < 127 for b in xored)
        score     = printable / len(xored)
        preview   = xored.decode("utf-8", errors="replace")[:45]
        candidates.append((score, key, preview, xored))

    candidates.sort(reverse=True)
    print()
    print(color(f"  {'KEY':<10} {'SCORE':<10} {'PREVIEW'}", C.DIM))
    print(color("─" * 60, C.CYAN))

    for score, key, preview, xored in candidates[:15]:
        score_clr = C.GREEN if score > 0.9 else C.YELLOW if score > 0.7 else C.DIM
        marker = ""
        xored_lower = xored.lower()
        if any(pat.lower() in xored_lower for pat in FLAG_PATTERNS):
            marker = color("  ◀◀ FLAG/CTF DETECTED!", C.GREEN + C.BOLD)
        elif any(w in preview.lower().split() for w in ("the", "and", "for", "flag")):
            marker = color("  ◀ likely plaintext", C.YELLOW)
        print(f"  {color(f'0x{key:02x} ({key:3})', C.CYAN):<16} "
              f"{color(f'{score*100:.0f}%', score_clr):<14} "
              f"{color(preview, C.WHITE)}{marker}")

    print()
    print(color("  [*] Showing top 15 by printable score.", C.DIM))
    print(color("─" * 60, C.CYAN))
    export_result({"module": "XOR-BruteForce", "input_len": len(data),
                   "best_key": f"0x{candidates[0][1]:02x}",
                   "best_preview": candidates[0][2]}, "octf_xor")
