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
