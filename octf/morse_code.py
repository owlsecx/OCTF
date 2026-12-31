from __future__ import annotations

from .colors import C, color
from .helpers import export_result, get_text, print_header, print_result

MORSE = {
    'A':'.-','B':'-...','C':'-.-.','D':'-..','E':'.','F':'..-.','G':'--.',
    'H':'....','I':'..','J':'.---','K':'-.-','L':'.-..','M':'--','N':'-.',
    'O':'---','P':'.--.','Q':'--.-','R':'.-.','S':'...','T':'-','U':'..-',
    'V':'...-','W':'.--','X':'-..-','Y':'-.--','Z':'--..',
    '0':'-----','1':'.----','2':'..---','3':'...--','4':'....-',
    '5':'.....','6':'-....','7':'--...','8':'---..','9':'----.',
    '.':'.-.-.-',',':'--..--','?':'..--..','!':'-.-.--','/':'-..-.',
    '@':'.--.-.',' ':'/',
}


MORSE_REV = {v: k for k, v in MORSE.items()}


def module_morse():
    print_header("Morse Code — Encode / Decode")
    print(color("  [E] Encode   [D] Decode   [0] Back", C.WHITE))
    print()
    try:
        mode = input(color("[»] Mode: ", C.YELLOW)).strip().upper()
    except (EOFError, KeyboardInterrupt):
        return
    if mode == "0": return
    text = get_text()
    if not text: return
    try:
        if mode == "E":
            result = " ".join(MORSE.get(ch.upper(), "?") for ch in text)
            print_result("Morse", "Encode", text, result)
            export_result({"module": "Morse-Encode", "input": text, "output": result}, "octf_morse")
        elif mode == "D":
            tokens = text.replace("/", " / ").split()
            chars = []
            for t in tokens:
                if t == "/":
                    chars.append(" ")
                else:
                    chars.append(MORSE_REV.get(t, "?"))
            result = "".join(chars)
            print_result("Morse", "Decode", text, result)
            export_result({"module": "Morse-Decode", "input": text, "output": result}, "octf_morse")
        else:
            print(color("[✘] Invalid mode.", C.RED))
    except Exception as e:
        print(color(f"\n[✘] Failed: {e}", C.RED))
