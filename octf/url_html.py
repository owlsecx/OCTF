from __future__ import annotations

import html
import urllib.parse

from .colors import C, color
from .helpers import export_result, get_text, print_header, print_result

def module_url_html():
    print_header("URL / HTML Encoder-Decoder")
    print(color("  [1] URL Encode      [2] URL Decode", C.WHITE))
    print(color("  [3] HTML Encode     [4] HTML Decode", C.WHITE))
    print(color("  [5] Double URL Enc  [6] All at once", C.WHITE))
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
            result = urllib.parse.quote(text, safe="")
            print_result("URL Encode", "Encode", text, result)
            export_result({"module": "URL-Encode", "input": text, "output": result}, "octf_url")
        elif choice == "2":
            result = urllib.parse.unquote(text)
            print_result("URL Decode", "Decode", text, result)
            export_result({"module": "URL-Decode", "input": text, "output": result}, "octf_url")
        elif choice == "3":
            result = html.escape(text)
            print_result("HTML Encode", "Encode", text, result)
            export_result({"module": "HTML-Encode", "input": text, "output": result}, "octf_url")
        elif choice == "4":
            result = html.unescape(text)
            print_result("HTML Decode", "Decode", text, result)
            export_result({"module": "HTML-Decode", "input": text, "output": result}, "octf_url")
        elif choice == "5":
            result = urllib.parse.quote(urllib.parse.quote(text, safe=""), safe="")
            print_result("Double URL Encode", "Encode", text, result)
            export_result({"module": "Double-URL-Encode", "input": text, "output": result}, "octf_url")
        elif choice == "6":
            print()
            print(color("─" * 60, C.CYAN))
            print(f"  {color('Input         :', C.CYAN)} {color(text, C.YELLOW)}")
            print(f"  {color('URL Encoded   :', C.CYAN)} {color(urllib.parse.quote(text, safe=''), C.GREEN)}")
            print(f"  {color('URL Decoded   :', C.CYAN)} {color(urllib.parse.unquote(text), C.GREEN)}")
            print(f"  {color('HTML Encoded  :', C.CYAN)} {color(html.escape(text), C.GREEN)}")
            print(f"  {color('HTML Decoded  :', C.CYAN)} {color(html.unescape(text), C.GREEN)}")
            print(f"  {color('Double URL    :', C.CYAN)} {color(urllib.parse.quote(urllib.parse.quote(text, safe=''), safe=''), C.GREEN)}")
            print(color("─" * 60, C.CYAN))
            export_result({"module": "URL-HTML-All", "input": text}, "octf_url")
        else:
            print(color("[✘] Invalid choice.", C.RED))
    except Exception as e:
        print(color(f"\n[✘] Failed: {e}", C.RED))
