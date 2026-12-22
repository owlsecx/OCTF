<h1 align="center">🦉 OCTF</h1>

<p align="center"><b>CTF Swiss Knife</b><br/>
encodings · hashes · ROT & XOR brute force · magic bytes · JWT · Morse · classical cryptanalysis</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Linux-0a0a0a?style=flat-square&labelColor=b30000" alt="Platform Linux"/>
  <img src="https://img.shields.io/badge/Category-OCore-0a0a0a?style=flat-square&labelColor=b30000" alt="Category OCore"/>
  <img src="https://img.shields.io/badge/License-GPL--3.0--only-0a0a0a?style=flat-square&labelColor=b30000" alt="License GPL-3.0-only"/>
  <img src="https://img.shields.io/badge/Python-3.8%2B-0a0a0a?style=flat-square&labelColor=b30000" alt="Python 3.8+"/>
  <img src="https://img.shields.io/badge/Deps-stdlib%20only-0a0a0a?style=flat-square&labelColor=b30000" alt="Deps stdlib only"/>
  <img src="https://img.shields.io/badge/OwlSec-Toolkit-0a0a0a?style=flat-square&labelColor=b30000" alt="OwlSec Toolkit"/>
  <img src="https://img.shields.io/badge/Version-1.0-0a0a0a?style=flat-square&labelColor=b30000" alt="Version 1.0"/>
</p>

<p align="center">
  <a href="https://github.com/owlsecx/OCTF/releases/tag/v1.0"><b>⬇️ Download v1.0</b></a> ·
  <a href="https://owlsec.org"><b>owlsec.org</b></a>
</p>

---

> ⚠️ **AUTHORISED USE ONLY** — Use OCTF only on challenges and data you are authorised to work on. It runs fully offline. Unauthorised use is illegal.

---

## 📌 Overview

> 🔓 **OCTF is fully open source.** The complete source code is published in this
> repository under the GNU GPL-3.0. Nothing is hidden: read it, build it, audit it.

OCTF is a terminal Swiss-army knife for CTF challenges: the grab-bag of
encode/decode, identification, and brute-force tasks you hit over and over during a
competition, all in one menu-driven tool with a few one-shot CLI shortcuts for the
ones you reach for most. **Standard library only** — nothing to install.

---

## 💭 Why I built this

Every CTF, the first hour is the same muscle memory: is this Base64 or Base58, what
file is this blob, what hash is `5f4dcc…`, let me see all the ROT shifts. I got tired
of tabbing between a dozen browser tools — half of which log whatever you paste into
them — so I folded the lot into one offline tool. OCTF is deliberately a junk drawer,
because that's exactly what the early game of a CTF needs: one place that does the
twenty small things fast, with no network and no telemetry. The `--demo` flag is there
so I can sanity-check it on a fresh VM in two seconds, and the CLI shortcuts exist
because `--rot` and `--hashid` are the two I run more than everything else combined.

---

## ✨ Features

- **Base encodings** — Base16/32/58/64/85/91 encode & decode.
- **Frequency analysis** — letter-frequency profiling for classical ciphers.
- **Magic bytes** — identify file types from their signatures.
- **JWT decoder** — split and decode header/payload without verification.
- **URL / HTML** — percent and entity encode/decode.
- **Hex ↔ String ↔ Binary** — convert freely between representations.
- **ROT brute force** — all 25 rotations at once.
- **Hash identifier** — guess hash type from length and prefix.
- **XOR brute force** — single-byte and multi-byte (key-length) XOR.
- **Morse** — encode/decode.
- **Classical cryptanalysis** — Vigenère key-length (Kasiski / index of
  coincidence), Atbash, Bacon.

---

## ⚙️ Requirements

- **Linux**
- Prebuilt binary: no Python needed
- From source: Python 3.8+ (standard library only)

---

## 📥 Install / Download

**Prebuilt Linux x86-64 binary** — download `OCTF` from the
[v1.0 release](https://github.com/owlsecx/OCTF/releases/tag/v1.0):

```bash
chmod +x OCTF
./OCTF --help
```

**From source:**

```bash
git clone https://github.com/owlsecx/OCTF.git
cd OCTF
python3 -m octf --help        # run in place
pip install .                  # or install the `octf` command
```

---

## 🚀 Usage

```bash
OCTF                                  # interactive menu
OCTF --demo                           # safe offline demo (ROT13 + hash ID + Morse)
OCTF --rot 'Uryyb Jbeyq'              # all ROT rotations
OCTF --hashid 5f4dcc3b5aa765d61d8327deb882cf99
OCTF --morse 'CTF FLAG'
OCTF --version
```

`--help` lists every option.

---

## 🗂️ Project layout

A Python package (`octf/`):

```
LICENSE
README.md
pyproject.toml
.gitignore
OCTF.desktop
octf/
octf/__init__.py
octf/__main__.py
octf/atbash_bacon.py
octf/banner.py
octf/base91.py
octf/base_encodings.py
octf/colors.py
octf/entry_point.py
octf/frequency_analysis.py
octf/hash_identifier.py
octf/help.py
octf/helpers.py
octf/hex_string_binary.py
octf/jwt_decoder.py
octf/magic_bytes.py
octf/main_menu.py
octf/morse_code.py
octf/multi_byte_xor.py
octf/rot_brute_force.py
octf/url_html.py
octf/vigenere_keylength.py
octf/xor_brute_force.py
```

---

## 🔍 Transparency

OCTF is fully open source: the complete code is in this repository, so you can read
exactly what it does. **No telemetry, no analytics, no licence check-in.** It uses only the Python standard library.
Verify it yourself — read the source.

Release signing, GPL compliance and vulnerability reporting:
[**TRUST.md**](https://github.com/owlsecx/owl-os/blob/main/TRUST.md)

---

## 🤝 Feedback and security

Report suspected vulnerabilities privately to **team@owlsec.org**. See the [security policy](https://github.com/owlsecx/owl-os/blob/main/SECURITY.md).

For non-security bugs and suggestions, [open an issue](https://github.com/owlsecx/OCTF/issues). Pull requests are welcome.

---

## 📦 Part of OwlSec Toolkit

This tool is part of the [OwlSec collection](https://github.com/owlsecx/owl-os#tools) of 313 open-source tools. [Owl OS 1.0 Security Core](https://owlsec.org) includes 275+ original tools and 100+ industry-standard tools.

🔗 [owlsec.org](https://owlsec.org)

---

## ©️ License

© 2026 Khaled.s.Haddad / Owlsec LLC

Released under the [GNU General Public License v3.0 only](LICENSE) (SPDX: `GPL-3.0-only`).
