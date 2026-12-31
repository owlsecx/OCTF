from __future__ import annotations

import os

from .colors import C, color
from .helpers import export_result, print_header

MAGIC_DB = {
    b'\xFF\xD8\xFF':          ("JPEG Image",         ".jpg"),
    b'\x89PNG\r\n\x1a\n':    ("PNG Image",           ".png"),
    b'GIF89a':                ("GIF Image",           ".gif"),
    b'GIF87a':                ("GIF Image",           ".gif"),
    b'BM':                    ("BMP Image",           ".bmp"),
    b'%PDF':                  ("PDF Document",        ".pdf"),
    b'PK\x03\x04':            ("ZIP Archive",         ".zip"),
    b'\x1f\x8b':              ("GZIP Archive",        ".gz"),
    b'BZh':                   ("BZIP2 Archive",       ".bz2"),
    b'Rar!\x1a\x07':          ("RAR Archive",         ".rar"),
    b'\x7fELF':               ("ELF Executable",      ".elf"),
    b'MZ':                    ("Windows PE/EXE",      ".exe"),
    b'\xca\xfe\xba\xbe':      ("Java Class File",     ".class"),
    b'OggS':                  ("OGG Audio",           ".ogg"),
    b'fLaC':                  ("FLAC Audio",          ".flac"),
    b'ID3':                   ("MP3 Audio",           ".mp3"),
    b'RIFF':                  ("WAV/AVI Media",       ".wav"),
    b'<!DOCTYPE':             ("HTML Document",       ".html"),
    b'<html':                 ("HTML Document",       ".html"),
    b'<?xml':                 ("XML Document",        ".xml"),
    b'SQLite format 3':       ("SQLite Database",     ".db"),
    b'-----BEGIN':            ("PEM Certificate/Key", ".pem"),
    b'\xef\xbb\xbf':          ("UTF-8 BOM Text",      ".txt"),
    b'\x00\x00\x00 ftyp':     ("MP4 Video",           ".mp4"),
    b'\x1aE\xdf\xa3':         ("MKV/WebM Video",      ".mkv"),
    b'OFT2':                  ("Outlook PST",         ".pst"),
    b'MSCF':                  ("Cabinet Archive",     ".cab"),
    b'7z\xbc\xaf\'\x1c':      ("7-Zip Archive",       ".7z"),
    b'\xfd7zXZ\x00':          ("XZ Archive",          ".xz"),
    b'\x04\x22\x4d\x18':      ("LZ4 Frame",           ".lz4"),
    b'\x28\xb5\x2f\xfd':      ("Zstandard",           ".zst"),
}


def module_magic_bytes():
    print_header("Magic Bytes — File Signature Detector")
    print(color("  [1] From file path", C.WHITE))
    print(color("  [2] From hex string (e.g. FFD8FF)", C.WHITE))
    print(color("  [0] Back", C.RED))
    print()
    try:
        choice = input(color("[»] Select: ", C.YELLOW)).strip()
    except (EOFError, KeyboardInterrupt):
        return
    if choice == "0": return

    raw    = None
    source = ""
    if choice == "1":
        try:
            path = input(color("[»] File path: ", C.CYAN)).strip()
        except (EOFError, KeyboardInterrupt):
            return
        path = os.path.abspath(os.path.expanduser(path))
        if not os.path.isfile(path):
            print(color(f"[✘] File not found: {path}", C.RED)); return
        try:
            with open(path, "rb") as f:
                raw = f.read(64)
        except OSError as e:
            print(color(f"[✘] Cannot read file: {e}", C.RED)); return
        source = path
    elif choice == "2":
        try:
            hex_str = input(color("[»] Hex string: ", C.CYAN)).strip().replace(" ", "")
        except (EOFError, KeyboardInterrupt):
            return
        try:
            raw = bytes.fromhex(hex_str)
            source = hex_str
        except Exception:
            print(color("[✘] Invalid hex.", C.RED)); return
    else:
        print(color("[✘] Invalid choice.", C.RED)); return

    if not raw: return

    print()
    print(color("─" * 60, C.CYAN))
    print(f"  {color('Source    :', C.CYAN)} {color(str(source)[:55], C.DIM)}")
    print(f"  {color('Hex Dump  :', C.CYAN)} {color(raw[:16].hex().upper(), C.WHITE)}")
    print(f"  {color('ASCII     :', C.CYAN)} {color(''.join(chr(b) if 32<=b<127 else '.' for b in raw[:16]), C.DIM)}")
    print()

    found = False
    for magic, (name, ext) in MAGIC_DB.items():
        if raw[:len(magic)] == magic:
            print(f"  {color('[✔]', C.GREEN)} {color('File Type :', C.CYAN)} {color(name, C.WHITE + C.BOLD)}")
            print(f"       {color('Extension :', C.CYAN)} {color(ext, C.GREEN)}")
            print(f"       {color('Signature :', C.CYAN)} {color(magic.hex().upper(), C.DIM)}")
            found = True
            export_result({"module": "MagicBytes", "source": source,
                           "file_type": name, "extension": ext}, "octf_magic")
            break
    if not found:
        print(color("  [?] Unknown signature — not in database", C.YELLOW))
        print(color(f"  [*] First bytes: {raw[:8].hex().upper()}", C.DIM))
    print(color("─" * 60, C.CYAN))
