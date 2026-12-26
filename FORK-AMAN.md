# Fork Aman ikimukti — Tauridium

Branch `fork-aman-ikimukti` dari github.com/Akkitto/Tauridium (MIT),
dikeraskan berdasarkan audit 27 Dec 2026 sebelum dipasang di laptop jokilepi.

## Pengerasan

1. **Auto-update notify-only** — cek versi tetap jalan, tapi
   `install_native_update` diblokir di backend Rust; aplikasi tidak pernah
   mengunduh/memasang/menghidupkan ulang dirinya sendiri. Update manual dari
   rilis fork ini setelah dicek.
2. **Mode lokal accountless saja** — `login` (sinkronisasi Ferdium)
   dinonaktifkan di backend, dan sesi server lama tidak pernah direstorasi
   (`restore_session` menolak sesi Server). Tidak ada kredensial yang dikirim
   ke api.ferdium.org atau server sinkronisasi mana pun.
3. **Recipe bawaan saja** — `save_custom_recipe` dan `import_custom_recipe`
   diblokir di backend, jadi tidak ada script pihak ketiga yang diinjeksi ke
   webview layanan. Injeksi yang tersisa hanya recipe bawaan (badge,
   notifikasi, tema) seperti Ferdium pada umumnya.

## Syarat pasang di jokilepi (Arch + Sway)

- Aktifkan gnome-keyring / Secret Service sebelum login layanan penting,
  agar kredensial sesi tersimpan di OS vault, bukan session-only.
- Pakai mode lokal accountless (satu-satunya mode di fork ini).
- Tes satu layanan dulu, pantau RAM dan hibernate di Linux, baru tambah.
- Build dari branch ini / rilis fork ini saja, cek checksum.

Belum dipasang; menunggu keputusan Mukti.
