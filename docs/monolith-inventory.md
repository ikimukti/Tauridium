# Inventaris monolit (issue #11)

## src/App.svelte: 145004 byte, 3424 baris
- `function\s+\w+`: 160
- `const\s+\w+\s*=\s*\$derived`: 20
- `<[A-Z]\w+`: 51

## src-tauri/src/main.rs: 117741 byte, 3254 baris
- `fn\s+\w+`: 107
- `#\[tauri::command\]`: 38
- `struct\s+\w+`: 6
- `enum\s+\w+`: 0

## tools/validate_release.py: 114348 byte, 2458 baris
- `def\s+\w+`: 18
- `class\s+\w+`: 0

## Rencana ekstraksi bertahap (tanpa ubah perilaku/IPC)

1. App.svelte: ekstrak panel Settings yang tersisa ke src/components/
   mengikuti pola Settings*.svelte yang sudah ada, satu panel per PR
   dengan test komponen (issue #20) sebelum memindah logika.
2. main.rs: pindahkan kelompok command per domain ke modul yang sudah
   ada (services/, app_settings/) satu domain per PR; bootstrap/state
   tetap di main.rs.
3. validate_release.py: pecah validator per domain di balik entrypoint
   yang sama; indeks test_patch_* ke domain yang dilindungi dibuat
   sebelum memindah, test historis tidak dihapus.

