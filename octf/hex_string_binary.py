from __future__ import annotations

from .colors import C, color
from .helpers import export_result, get_text, print_header, print_result

def module_converter():
    print_header("Hex ↔ String ↔ Binary Converter")
    print(color("  [1] String→Hex   [2] Hex→String", C.WHITE))
    print(color("  [3] String→Bin   [4] Bin→String", C.WHITE))
    print(color("  [5] Hex→Binary   [6] Binary→Hex", C.WHITE))
    print(color("  [7] All formats at once", C.WHITE))
    print(color("  [0] Back", C.RED))
    print()
    try:
        choice = input(color("[»] Select: ", C.YELLOW)).strip()
    except (EOFError, KeyboardInterrupt):
        return
    if choice == "0": return
    text = get_text()
    if not text: return

    try:
        if choice == "1":
            result = text.encode().hex()
            print_result("String→Hex", "Convert", text, result)
            export_result({"module": "String→Hex", "input": text, "output": result}, "octf_conv")
        elif choice == "2":
            result = bytes.fromhex(text.replace(" ", "")).decode("utf-8", errors="replace")
            print_result("Hex→String", "Convert", text, result)
            export_result({"module": "Hex→String", "input": text, "output": result}, "octf_conv")
        elif choice == "3":
            result = " ".join(format(b, '08b') for b in text.encode())
            print_result("String→Binary", "Convert", text, result)
            export_result({"module": "String→Binary", "input": text, "output": result}, "octf_conv")
        elif choice == "4":
            tokens = text.split()
            if not all(len(t) == 8 and all(c in '01' for c in t) for t in tokens):
                print(color("[✘] Input must be space-separated 8-bit binary values.", C.RED)); return
            result = bytes(int(b, 2) for b in tokens).decode("utf-8", errors="replace")
            print_result("Binary→String", "Convert", text, result)
            export_result({"module": "Binary→String", "input": text, "output": result}, "octf_conv")
        elif choice == "5":
            result = " ".join(format(int(h, 16), '08b') for h in text.split())
            print_result("Hex→Binary", "Convert", text, result)
            export_result({"module": "Hex→Binary", "input": text, "output": result}, "octf_conv")
        elif choice == "6":
            tokens = text.split()
            result = "".join(format(int(b, 2), '02x') for b in tokens)
            print_result("Binary→Hex", "Convert", text, result)
            export_result({"module": "Binary→Hex", "input": text, "output": result}, "octf_conv")
        elif choice == "7":
            enc = text.encode()
            bin_str = ' '.join(format(b, '08b') for b in enc)
            print()
            print(color("─" * 60, C.CYAN))
            print(f"  {color('Input   :', C.CYAN)} {color(text, C.YELLOW)}")
            print(f"  {color('Hex     :', C.CYAN)} {color(enc.hex(), C.GREEN)}")
            bin_display = bin_str[:70] + ("..." if len(bin_str) > 70 else "")
            print(f"  {color('Binary  :', C.CYAN)} {color(bin_display, C.GREEN)}")
            print(f"  {color('Octal   :', C.CYAN)} {color(' '.join(format(b, '03o') for b in enc), C.GREEN)}")
            print(f"  {color('Decimal :', C.CYAN)} {color(' '.join(str(b) for b in enc), C.GREEN)}")
            print(color("─" * 60, C.CYAN))
            export_result({"module": "Converter-All", "input": text,
                           "hex": enc.hex(), "binary": bin_str}, "octf_conv")
        else:
            print(color("[✘] Invalid choice.", C.RED))
    except Exception as e:
        print(color(f"\n[✘] Failed: {e}", C.RED))
