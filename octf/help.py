from __future__ import annotations

from .colors import C, color

def show_help():
    print()
    print(color("╔" + "═" * 58 + "╗", C.CYAN))
    print(color("║", C.CYAN) + color("               OCTF — Help & Usage                   ", C.BOLD + C.WHITE) + color("║", C.CYAN))
    print(color("╠" + "═" * 58 + "╣", C.CYAN))
    sections = [
        ("DESCRIPTION", [
            "OCTF is a CTF Swiss Knife for encoding, decoding,",
            "analysis, and brute-force tasks in competitions.",
        ]),
        ("MODULES", [
            "[1] Base Encodings   — Base16/32/64/85/91 en/decode",
            "[2] Frequency Anal.  — Letter frequency + IC score",
            "[3] Magic Bytes      — File signature identification",
            "[4] JWT Decoder      — Decode JWT header & payload",
            "[5] URL / HTML       — URL and HTML en/decode",
            "[6] Hex↔String↔Bin  — Convert between formats",
            "[7] ROT Brute Force  — Try all 25 ROT rotations",
            "[8] Hash Identifier  — Identify hash type by length",
            "[9] XOR Brute Force  — Single-byte XOR key finder",
        ]),
        ("OUTPUT", [
            "Export results as JSON, TXT, or append to log.",
            "Log file: octf_log.txt",
        ]),
        ("COMPANION TOOLS", [
            "OCrypt   — Modern encryption   (owlsec.org)",
            "OClassic — Classical ciphers   (owlsec.org)",
            "OSteg    — Steganography       (owlsec.org)",
        ]),
        ("DISCLAIMER", [
            "OCTF is for educational and CTF use only.",
            "Do not use against unauthorized systems.",
        ]),
    ]
    for title, lines in sections:
        header_line = f"  ┌─ {title}"
        padding = 58 - len(header_line)
        print(color("║", C.CYAN) + color(header_line, C.YELLOW) + " " * max(padding, 0) + color("║", C.CYAN))
        for line in lines:
            padded = f"  │  {line}"
            pad_w = 58 - len(padded)
            print(color("║", C.CYAN) + color(padded, C.WHITE) + " " * max(pad_w, 0) + color("║", C.CYAN))
        print(color("║", C.CYAN) + " " * 58 + color("║", C.CYAN))
    print(color("╚" + "═" * 58 + "╝", C.CYAN))
    print()
