#!/usr/bin/env python3
"""Cek provenance vendor + konsistensi lockfile (issue #10).

Gagal bila: direktori vendor/ tanpa penyebutan di
vendor/RUNTIME-PROVENANCE.md atau TAURIDIUM-PATCH.md, lockfile vendor
hilang, atau patch path di Cargo.toml menunjuk direktori tak ada.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors = []
provenance = (ROOT / "vendor/RUNTIME-PROVENANCE.md").read_text(errors="replace")
for vendor_dir in sorted(p for p in (ROOT / "vendor").iterdir() if p.is_dir()):
    name = vendor_dir.name
    documented = name in provenance or (vendor_dir / "TAURIDIUM-PATCH.md").is_file()
    if not documented:
        errors.append(f"vendor/{name} tanpa provenance/patch doc")
cargo = (ROOT / "src-tauri/Cargo.toml").read_text(errors="replace")
for path in re.findall(r'path\s*=\s*"(\.\./vendor/[^"]+)"', cargo):
    if not (ROOT / "src-tauri" / path).resolve().is_dir():
        errors.append(f"patch path hilang: {path}")
for lock in ["src-tauri/Cargo.lock", "package-lock.json"]:
    if not (ROOT / lock).is_file():
        errors.append(f"lockfile hilang: {lock}")
vendor_locks = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "vendor").rglob("Cargo.lock"))
print(f"lockfile vendor terinventaris: {len(vendor_locks)}")
for lock in vendor_locks:
    print(f"  {lock}")
if errors:
    print("GAGAL:\n- " + "\n- ".join(errors))
    sys.exit(1)
print("OK: provenance vendor dan patch path konsisten.")
