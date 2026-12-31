from __future__ import annotations

from collections import Counter

from .colors import C, color
from .helpers import export_result, get_text, print_header

EN_FREQ = {'E':12.7,'T':9.1,'A':8.2,'O':7.5,'I':7.0,'N':6.7,'S':6.3,'H':6.1,
           'R':6.0,'D':4.3,'L':4.0,'C':2.8,'U':2.8,'M':2.4,'W':2.4,'F':2.2,
           'G':2.0,'Y':2.0,'P':1.9,'B':1.5,'V':1.0,'K':0.8,'J':0.2,'X':0.2,
           'Q':0.1,'Z':0.1}


def module_frequency():
    print_header("Frequency Analysis")
    print(color("  [*] Letter frequency + Index of Coincidence (IC)\n", C.DIM))
    text = get_text()
    if not text: return
    letters = [c.upper() for c in text if c.isascii() and c.isalpha()]
    if not letters:
        print(color("[✘] No alphabetic characters found.", C.RED)); return
    total = len(letters)
    freq  = Counter(letters)
    n     = total
    ic    = sum(f * (f - 1) for f in freq.values()) / (n * (n - 1)) if n > 1 else 0

    print()
    print(color("─" * 60, C.CYAN))
    print(f"  {color('Total letters :', C.CYAN)} {color(str(total), C.WHITE)}")
    ic_hint = color("→ Monoalphabetic (Caesar/Atbash)", C.GREEN) if ic > 0.06 else \
              color("→ Polyalphabetic (Vigenere)", C.YELLOW) if ic > 0.04 else \
              color("→ Random / encrypted", C.RED)
    print(f"  {color('IC Score      :', C.CYAN)} {color(f'{ic:.4f}', C.WHITE)}  {ic_hint}")
    print()
    print(color(f"  {'LTR':<6} {'CNT':<6} {'%':<8} {'EN%':<8} {'BAR'}", C.DIM))
    print(color("─" * 60, C.CYAN))
    results = {}
    for letter, count in sorted(freq.items(), key=lambda x: -x[1])[:15]:
        pct     = count / total * 100
        en_pct  = EN_FREQ.get(letter, 0)
        bar     = "█" * int(pct / 1.5)
        diff_clr = C.GREEN if abs(pct - en_pct) < 3 else C.YELLOW if abs(pct - en_pct) < 6 else C.RED
        print(f"  {color(letter, C.CYAN):<8} {color(str(count), C.WHITE):<8} "
              f"{color(f'{pct:.1f}%', diff_clr):<16} {color(f'{en_pct:.1f}%', C.DIM):<14} {color(bar, C.CYAN)}")
        results[letter] = round(pct, 2)
    most_common = freq.most_common(1)[0][0]
    shift = (ord(most_common) - ord('E')) % 26
    print()
    print(color(f"  [*] Most frequent: {most_common} → Possible Caesar shift: {shift}", C.YELLOW))
    print(color("─" * 60, C.CYAN))
    export_result({"module": "Frequency", "ic": round(ic, 4),
                   "possible_shift": shift, "frequencies": results}, "octf_freq")
