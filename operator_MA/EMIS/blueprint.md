# EMIS blueprint

Sistem utama EMIS: pusat identitas, data madrasah, dan kemungkinan sumber SSO untuk sistem lain.

## Subfolder
- `research/` → endpoint login, payload, recaptcha, session model, SSO behavior
- `automation/` → script eksperimen login, session reuse, scraping, SOP semi-otomatis
- `notes/` → catatan tugas operator, hambatan UI, perubahan perilaku situs

## Temuan awal
- Host utama: `https://emis.kemenag.go.id/login`
- API terindikasi: `https://api-emis.kemenag.go.id/v1`
- Endpoint login yang sudah teridentifikasi: `POST /v1/accounts/login`
- Field yang sudah terkonfirmasi dari respons validasi: `keyLogin`, `recaptcha`
- Masih perlu dianalisa: format `keyLogin`, mekanisme recaptcha, struktur token sesi

## Target otomatisasi
- Login yang stabil
- Deteksi status sesi
- Ambil token / session info yang bisa dipakai lintas sistem
- Dokumentasi request penting yang aman dipakai ulang

## Risiko
- Recaptcha
- SPA / frontend dinamis
- Potensi perubahan endpoint tanpa pemberitahuan
