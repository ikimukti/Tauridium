#!/usr/bin/env python3
"""Inventaris komposisi tiga file terbesar (issue #11): hitung baris,
fungsi/komponen per pola, tanpa mengubah perilaku. Output markdown."""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILES = {
    "src/App.svelte": [r"function\s+\w+", r"const\s+\w+\s*=\s*\$derived", r"<[A-Z]\w+"],
    "src-tauri/src/main.rs": [r"fn\s+\w+", r"#\[tauri::command\]", r"struct\s+\w+", r"enum\s+\w+"],
    "tools/validate_release.py": [r"def\s+\w+", r"class\s+\w+"],
}
print("# Inventaris monolit (issue #11)\n")
for rel, patterns in FILES.items():
    text = (ROOT / rel).read_text(errors="replace")
    print(f"## {rel}: {len(text.encode())} byte, {text.count(chr(10)) + 1} baris")
    for pattern in patterns:
        print(f"- `{pattern}`: {len(re.findall(pattern, text))}")
    print()
print("""## Rencana ekstraksi bertahap (tanpa ubah perilaku/IPC)

1. App.svelte: ekstrak panel Settings yang tersisa ke src/components/
   mengikuti pola Settings*.svelte yang sudah ada, satu panel per PR
   dengan test komponen (issue #20) sebelum memindah logika.
2. main.rs: pindahkan kelompok command per domain ke modul yang sudah
   ada (services/, app_settings/) satu domain per PR; bootstrap/state
   tetap di main.rs.
3. validate_release.py: pecah validator per domain di balik entrypoint
   yang sama; indeks test_patch_* ke domain yang dilindungi dibuat
   sebelum memindah, test historis tidak dihapus.
""")
