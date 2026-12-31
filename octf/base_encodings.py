from __future__ import annotations

import base64

from .base91 import base91_decode, base91_encode
from .colors import C, color
from .helpers import export_result, get_text, print_header, print_result

def module_base_encodings():
    print_header("Base Encodings — 16 / 32 / 64 / 85 / 91")
    print(color("  [1] Base16   [2] Base32   [3] Base64", C.WHITE))
    print(color("  [4] Base85   [5] Base91   [6] Auto-Decode all", C.WHITE))
    print(color("  [0] Back", C.RED))
    print()
    try:
        base_choice = input(color("[»] Select: ", C.YELLOW)).strip()
    except (EOFError, KeyboardInterrupt):
        return
    if base_choice == "0": return

    if base_choice == "6":
        text = get_text()
        if not text: return
        print()
        print(color("  Auto-Decode Results:", C.CYAN + C.BOLD))
        print(color("─" * 60, C.CYAN))
        decoders = [
            ("Base16", lambda t: bytes.fromhex(t).decode("utf-8", errors="replace")),
            ("Base32", lambda t: base64.b32decode(t + "=" * ((8 - len(t) % 8) % 8)).decode("utf-8", errors="replace")),
            ("Base64", lambda t: base64.b64decode(t + "==").decode("utf-8", errors="replace")),
            ("Base85", lambda t: base64.b85decode(t).decode("utf-8", errors="replace")),
            ("Base91", lambda t: base91_decode(t).decode("utf-8", errors="replace")),
        ]
        results = {}
        for name, fn in decoders:
            try:
                result = fn(text)
                ok = all(32 <= ord(c) < 127 or c in '\n\r\t' for c in result)
                status = color("[✔]", C.GREEN) if ok else color("[~]", C.YELLOW)
                preview = result[:55] + ("..." if len(result) > 55 else "")
                print(f"  {status} {color(name+':', C.CYAN):<16} {color(preview, C.WHITE)}")
                results[name] = result
            except Exception:
                print(f"  {color('[✘]', C.RED)} {color(name+':', C.CYAN):<16} {color('Failed', C.DIM)}")
        export_result({"module": "Base-Auto", "input": text, **results}, "octf_base")
        return

    print(color("\n  [E] Encode   [D] Decode", C.WHITE))
    try:
        mode = input(color("[»] Mode: ", C.YELLOW)).strip().upper()
    except (EOFError, KeyboardInterrupt):
        return
    if mode not in ("E", "D"):
        print(color("[✘] Invalid mode. Choose E or D.", C.RED))
        return
    text = get_text()
    if not text: return

    try:
        names = {"1": "Base16", "2": "Base32", "3": "Base64", "4": "Base85", "5": "Base91"}
        name  = names.get(base_choice, "Base?")
        if base_choice == "1":
            result = text.encode().hex().upper() if mode == "E" else bytes.fromhex(text).decode("utf-8", errors="replace")
        elif base_choice == "2":
            result = base64.b32encode(text.encode()).decode() if mode == "E" else base64.b32decode(text + "=" * ((8 - len(text) % 8) % 8)).decode("utf-8", errors="replace")
        elif base_choice == "3":
            result = base64.b64encode(text.encode()).decode() if mode == "E" else base64.b64decode(text + "==").decode("utf-8", errors="replace")
        elif base_choice == "4":
            result = base64.b85encode(text.encode()).decode() if mode == "E" else base64.b85decode(text).decode("utf-8", errors="replace")
        elif base_choice == "5":
            result = base91_encode(text.encode()) if mode == "E" else base91_decode(text).decode("utf-8", errors="replace")
        else:
            print(color("[✘] Invalid base choice.", C.RED))
            return
        print_result(name, "Encode" if mode == "E" else "Decode", text, result)
        export_result({"module": name, "mode": mode, "input": text, "output": result}, "octf_base")
    except Exception as e:
        print(color(f"\n[✘] Failed: {e}", C.RED))
