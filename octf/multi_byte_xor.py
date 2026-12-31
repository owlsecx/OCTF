from __future__ import annotations

from .colors import C, color
from .helpers import export_result, get_text, print_header, print_result

def module_xor_multi():
    print_header("Multi-Byte / Repeating-Key XOR")
    print(color("  [1] Encrypt/Decrypt with known key", C.WHITE))
    print(color("  [2] Brute key-length (1-16) + crib search", C.WHITE))
    print(color("  [0] Back", C.RED))
    print()
    try:
        choice = input(color("[»] Select: ", C.YELLOW)).strip()
    except (EOFError, KeyboardInterrupt):
        return
    if choice == "0": return
    print(color("  Input as hex [H] or text [T]?", C.WHITE))
    try:
        src = input(color("[»] Format: ", C.YELLOW)).strip().upper()
    except (EOFError, KeyboardInterrupt):
        return
    text = get_text()
    if not text: return
    try:
        data = bytes.fromhex(text.replace(" ", "")) if src == "H" else text.encode("latin1")
    except Exception as e:
        print(color(f"[✘] Parse error: {e}", C.RED)); return
    if choice == "1":
        try:
            key_s = input(color("[»] Key (text): ", C.CYAN)).strip()
        except (EOFError, KeyboardInterrupt):
            return
        if not key_s:
            print(color("[✘] Empty key.", C.RED)); return
        key = key_s.encode("latin1")
        out = bytes(data[i] ^ key[i % len(key)] for i in range(len(data)))
        preview = out.decode("utf-8", errors="replace")
        print_result("XOR Multi", f"key={key_s!r}", text[:60], preview)
        export_result({"module": "XOR-Multi", "key": key_s, "hex": out.hex(),
                       "preview": preview}, "octf_xorm")
    elif choice == "2":
        crib = "flag"
        try:
            crib_in = input(color("[»] Crib/known plaintext (Enter=flag): ", C.CYAN)).strip()
            if crib_in: crib = crib_in.lower()
        except (EOFError, KeyboardInterrupt):
            return
        print()
        print(color(f"  {'LEN':<6} {'KEY(hex)':<34} {'PREVIEW'}", C.DIM))
        print(color("─" * 60, C.CYAN))
        hits = []
        for klen in range(1, 17):
            # Guess key bytes by maximising printable score per position
            key = bytearray(klen)
            for pos in range(klen):
                best_k, best_s = 0, -1
                chunk = data[pos::klen]
                for kb in range(256):
                    xored = bytes(b ^ kb for b in chunk)
                    score = sum(32 <= b < 127 or b in (9, 10, 13) for b in xored) / max(len(xored), 1)
                    if score > best_s:
                        best_s, best_k = score, kb
                key[pos] = best_k
            out = bytes(data[i] ^ key[i % klen] for i in range(len(data)))
            preview = out.decode("utf-8", errors="replace")[:40]
            marker = ""
            if crib.encode() in out.lower():
                marker = color("  ◀ CRIB HIT", C.GREEN + C.BOLD)
                hits.append((klen, key.hex(), preview))
            print(f"  {color(str(klen), C.CYAN):<8} {color(key.hex(), C.WHITE):<36} "
                  f"{color(preview, C.WHITE)}{marker}")
        export_result({"module": "XOR-Multi-Brute", "crib": crib,
                       "hits": [{"klen": h[0], "key": h[1], "preview": h[2]} for h in hits]},
                      "octf_xorm")
    else:
        print(color("[✘] Invalid choice.", C.RED))
