from __future__ import annotations

import re

from .colors import C, color
from .helpers import export_result, get_text, print_header, print_result

def module_atbash_bacon():
    print_header("Atbash / Bacon Cipher")
    print(color("  [1] Atbash Encode/Decode  [2] Bacon Encode  [3] Bacon Decode", C.WHITE))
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
            def atbash(ch):
                if "A" <= ch <= "Z": return chr(ord('Z') - (ord(ch) - ord('A')))
                if "a" <= ch <= "z": return chr(ord('z') - (ord(ch) - ord('a')))
                return ch
            result = "".join(atbash(c) for c in text)
            print_result("Atbash", "Encode/Decode", text, result)
            export_result({"module": "Atbash", "input": text, "output": result}, "octf_atbash")
        elif choice == "2":
            bacon = {chr(ord('A')+i): format(i, '05b').replace('0','a').replace('1','b')
                     for i in range(26)}
            result = " ".join(bacon.get(c.upper(), "?") for c in text if c.isascii() and c.isalpha())
            print_result("Bacon", "Encode", text, result)
            export_result({"module": "Bacon-Encode", "input": text, "output": result}, "octf_bacon")
        elif choice == "3":
            rev = {format(i, '05b').replace('0','a').replace('1','b'): chr(ord('A')+i)
                   for i in range(26)}
            cleaned = re.sub(r"[^abAB]", "", text).lower()
            chars = [rev.get(cleaned[i:i+5], "?") for i in range(0, len(cleaned)//5*5, 5)]
            result = "".join(chars)
            print_result("Bacon", "Decode", text, result)
            export_result({"module": "Bacon-Decode", "input": text, "output": result}, "octf_bacon")
        else:
            print(color("[✘] Invalid choice.", C.RED))
    except Exception as e:
        print(color(f"\n[✘] Failed: {e}", C.RED))
