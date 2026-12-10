from __future__ import annotations

import base64
import json

from .colors import C, color
from .helpers import export_result, print_header

def module_jwt():
    print_header("JWT Decoder")
    print(color("  [*] Decodes JWT header and payload (no verification)\n", C.DIM))
    try:
        token = input(color("[»] Paste JWT token: ", C.CYAN)).strip()
    except (EOFError, KeyboardInterrupt):
        return
    if not token: return
    parts = token.split(".")
    if len(parts) != 3:
        print(color("[✘] Invalid JWT — expected 3 parts separated by '.'", C.RED)); return

    def decode_part(p):
        p += "=" * ((4 - len(p) % 4) % 4)
        return json.loads(base64.urlsafe_b64decode(p).decode("utf-8", errors="replace"))

    try:
        header  = decode_part(parts[0])
        payload = decode_part(parts[1])
        # Safely decode signature — pad and ignore errors
        sig_raw = parts[2] + "=" * ((4 - len(parts[2]) % 4) % 4)
        try:
            sig_hex = base64.urlsafe_b64decode(sig_raw).hex()
        except Exception:
            sig_hex = "(unable to decode)"

        print()
        print(color("─" * 60, C.CYAN))
        print(color("  ── Header ───────────────────────────────────────────", C.DIM))
        for k, v in header.items():
            clr = C.RED if str(v).upper() == "NONE" else C.WHITE
            print(f"  {color(k+':', C.CYAN):<20} {color(str(v), clr)}")
        print()
        print(color("  ── Payload ──────────────────────────────────────────", C.DIM))
        for k, v in payload.items():
            label = ""
            if k in ("exp", "iat", "nbf"):
                try:
                    from datetime import datetime as dt
                    label = color(f"  ({dt.utcfromtimestamp(int(v)).strftime('%Y-%m-%d %H:%M:%S UTC')})", C.DIM)
                except Exception:
                    pass
            print(f"  {color(k+':', C.CYAN):<20} {color(str(v), C.YELLOW)}{label}")
        print()
        print(color("  ── Signature ────────────────────────────────────────", C.DIM))
        sig_display = sig_hex[:56] + ("..." if len(sig_hex) > 56 else "")
        print(f"  {color('Hex:', C.CYAN)} {color(sig_display, C.DIM)}")
        alg = header.get("alg", "").upper()
        if alg == "NONE":
            print(color("\n  [⚠] Algorithm 'none' — No signature verification!", C.RED + C.BOLD))
        print(color("─" * 60, C.CYAN))
        export_result({"module": "JWT", "algorithm": alg,
                       "header": str(header), "payload": str(payload)}, "octf_jwt")
    except Exception as e:
        print(color(f"\n[✘] Failed: {e}", C.RED))
