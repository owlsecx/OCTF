from __future__ import annotations

from .colors import C, color

def banner():
    print(color(r"""
   ██████╗  ██████╗████████╗███████╗
  ██╔═══██╗██╔════╝╚══██╔══╝██╔════╝
  ██║   ██║██║        ██║   █████╗
  ██║   ██║██║        ██║   ██╔══╝
  ╚██████╔╝╚██████╗   ██║   ██║
   ╚═════╝  ╚═════╝   ╚═╝   ╚═╝
""", C.CYAN))
    print(color("              CTF Swiss Knife  v2.0", C.MAGENTA))
    print(color("  Base|Freq|MagicBytes|JWT|URL|Hex|ROT|Hash|XOR", C.WHITE))
    print()
    print(color("  Author  : ", C.DIM + C.WHITE) + color("khaled.s.haddad", C.CYAN) +
          color("   |   Website : ", C.DIM + C.WHITE) + color("owlsec.org", C.CYAN))
    print(color("─" * 60, C.CYAN))
    print()
