# Rilis fork ikimukti — provenance & tanda tangan

Rilis fork-aman dibangun manual; checksum di halaman yang sama tidak
membuktikan keaslian bila akun/halaman rilis dikompromikan. Untuk rilis
fork berikutnya wajib:

1. Catat provenance di body rilis: commit persis, branch, toolchain
   (rustc/node versi), perintah build persis, dan hash SHA-256 artefak.
2. Terbitkan tanda tangan terpisah (minisign atau GPG) untuk artefak +
   checksum, beserta fingerprint kunci publik di README/dokumen ini.
3. Instruksi verifikasi untuk pengguna, mis. minisign:
   `minisign -Vm Tauridium_<versi>_amd64.AppImage -P <public-key>`
   dan `sha256sum -c Tauridium_<versi>_amd64.AppImage.sha256`.
4. Gerbang sebelum rilis: CI Woodpecker hijau di commit itu, issue #1
   (kotak hitam Settings > Workspaces) dan #2 (single-instance Linux)
   diverifikasi ulang skenario satunya di toolmanpc (screenshot +
   dua kali launch), karena keduanya saling terkait lewat webview.

Kunci penandatanganan fork belum diterbitkan; itu keputusan pemilik
(Megan) dan gerbang rilis berikutnya, bukan sesuatu yang dibuat sepihak
di repo.
