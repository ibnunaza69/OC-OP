# PDUM blueprint

Sistem PDUM yang disebut login dengan SSO EMIS.

## Subfolder
- `research/` → alur SSO dari EMIS ke PDUM, dependency session, menu penting
- `automation/` → eksperimen akses dan validasi sesi
- `notes/` → SOP manusia dan kendala operasional

## Data awal
- URL: `https://pdum.hdmadrasah.id`
- Login: menggunakan SSO EMIS

## Hipotesis awal
- Jika SSO EMIS stabil, PDUM kemungkinan lebih mudah diautomasi daripada login standalone yang bercaptcha.
- Perlu verifikasi apakah PDUM membaca cookie EMIS, token redirect, atau endpoint handshake lain.
