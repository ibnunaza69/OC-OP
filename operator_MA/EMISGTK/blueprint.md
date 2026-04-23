# EMISGTK blueprint

Sistem EMISGTK dev yang menerima alur login berbasis SSO dari EMIS.

## Subfolder
- `research/` → callback SSO, signal loader, dependency ke api-emis, session hasil login
- `automation/` → script uji callback, validasi sesi, workflow tugas GTK
- `notes/` → catatan UI, menu, data, dan hambatan kerja

## Temuan awal
- Login page: `https://dev-emisgtk.kemenag.go.id/login`
- SSO signal dimuat dari: `https://api-emis.kemenag.go.id/v1/accounts/sso/signal`
- Callback login terdeteksi: `POST /akun/sso/callback/`
- Payload callback memakai field: `sso_token`
- Token contoh yang diberikan sebelumnya saat diuji menghasilkan 401/error

## Target otomatisasi
- Deteksi kapan `$EMIS` valid
- Reproduksi alur callback SSO
- Verifikasi halaman pasca-login
- Dokumentasi endpoint dan syarat session

## Flow aktivasi PTK via login biasa
Flow ini sudah terverifikasi untuk akun PTK yang bisa login langsung tanpa SSO admin:

1. Buka `GET https://dev-emisgtk.kemenag.go.id/login`
2. Ambil `csrfmiddlewaretoken` dari form login
3. Kirim `POST /login` dengan field:
   - `csrfmiddlewaretoken`
   - `email`
   - `password`
4. Jika berhasil, sesi redirect ke `/dashboard/`
5. Buka menu aktivasi PTK di:
   - `GET /ptk/aktivasi-ptk/`
6. Ambil `csrfmiddlewaretoken` dari form aktivasi
7. Jalankan aktivasi dengan:
   - `POST /ptk/aktivasi-ptk/proses/`
   - payload hanya `csrfmiddlewaretoken`
8. Verifikasi hasil dari alert halaman, misalnya:
   - `PTK berhasil diaktifkan untuk TA 2025/2026 Genap`
   - atau `Status PTK Anda sudah aktif.`

## Catatan operasional aktivasi PTK
- Untuk akun PTK, menu `Aktivasi PTK` terlihat sebelum aktivasi penuh selesai.
- Aktivasi ini adalah aksi write eksternal, jadi harus dilakukan hanya saat diminta operator.
- Password akun PTK jangan ditulis ke `blueprint.md`, `MEMORY.md`, atau dokumen workspace lain yang bersifat naratif.
- Kredensial login PTK EMISGTK yang pernah diberikan operator disimpan lokal di file terbatas: `operator_MA/shared/.secrets/emisgtk_ptk_accounts.json`.
- File kredensial lokal itu dipakai ulang untuk otomasi login PTK, termasuk pengecekan `Insentif Non-ASN`, tanpa perlu operator mengirim file yang sama berulang kali.
- Saat butuh rekap pengecekan terbaru, gunakan script: `operator_MA/shared/scripts/check_emisgtk_insentif_non_asn.py`.
- Untuk pengiriman Telegram otomatis laporan Insentif Non-ASN, gunakan: `operator_MA/shared/scripts/send_emisgtk_insentif_non_asn_report.py`.
- Semua jadwal kirim otomatis untuk operator mengikuti zona waktu default **WIB / Asia/Jakarta**, kecuali operator meminta zona waktu lain.
- Laporan terbaru sekarang membawa label fungsi (`Guru`/`Staf` jika ada di sumber data) dan pemisahan jenis kelamin (`Laki-laki` / `Perempuan` / `Belum diketahui`).
- Hasil terbaru disimpan di:
  - `operator_MA/EMISGTK/automation/insentif_non_asn_check_latest.csv`
  - `operator_MA/EMISGTK/automation/insentif_non_asn_check_latest.md`
  - `operator_MA/EMISGTK/automation/insentif_non_asn_check_latest_compact.md`
  - `operator_MA/EMISGTK/automation/insentif_non_asn_check_latest.json`
- State perbandingan laporan otomatis disimpan lokal di `operator_MA/EMISGTK/automation/insentif_non_asn_last_sent_state.json` dan tidak perlu dikirim ke git.
- Setelah aktivasi berhasil, status bisa berubah menjadi sudah aktif dan badge peringatan pada menu aktivasi hilang.
