from __future__ import annotations

from collections import Counter

from .colors import C, color
from .helpers import export_result, get_text, print_header

def module_vigenere_kl():
    print_header("Vigenère Key-Length Estimator (IC + Kasiski)")
    text = get_text()
    if not text: return
    letters = [c.upper() for c in text if c.isascii() and c.isalpha()]
    if len(letters) < 20:
        print(color("[✘] Need at least 20 alphabetic characters.", C.RED)); return
    print()
    print(color("  Index of Coincidence by assumed key length:", C.CYAN + C.BOLD))
    print(color("─" * 60, C.CYAN))
    scores = []
    for klen in range(1, 21):
        ics = []
        for i in range(klen):
            stream = letters[i::klen]
            n = len(stream)
            if n < 2: continue
            freq = Counter(stream)
            ic = sum(f * (f - 1) for f in freq.values()) / (n * (n - 1))
            ics.append(ic)
        avg = sum(ics) / len(ics) if ics else 0
        scores.append((avg, klen))
        bar = "█" * int(avg * 200)
        hint = color(" ← English-like", C.GREEN) if avg > 0.055 else ""
        print(f"  {color(f'k={klen:2}', C.CYAN)}  IC={color(f'{avg:.4f}', C.WHITE)}  "
              f"{color(bar, C.CYAN)}{hint}")
    scores.sort(reverse=True)
    best = [k for _, k in scores[:3]]
    print()
    print(color(f"  [*] Likely key lengths: {', '.join(map(str, best))}", C.YELLOW))
    # Kasiski: repeated trigrams
    s = "".join(letters)
    distances = []
    for i in range(len(s) - 3):
        tri = s[i:i+3]
        j = s.find(tri, i + 3)
        if j != -1:
            distances.append(j - i)
    if distances:
        from math import gcd
        from functools import reduce
        g = reduce(gcd, distances[:50])
        print(color(f"  [*] Kasiski GCD of distances ≈ {g} (sample of {len(distances)} repeats)", C.DIM))
    print(color("─" * 60, C.CYAN))
    export_result({"module": "Vigenere-KL", "likely": best,
                   "ics": {k: round(a, 4) for a, k in scores}}, "octf_vig")
