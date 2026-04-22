# Analisa awal operator_MA

## Gambaran umum
Tujuan utama folder ini adalah membangun basis pengetahuan dan fondasi otomasi untuk situs kerja operator MA: EMIS, EMISGTK, SIMPATIKA, dan PDUM.

## Temuan awal
### EMIS
- Frontend utama: `https://emis.kemenag.go.id/login`
- API terindikasi: `https://api-emis.kemenag.go.id/v1`
- Endpoint login yang sudah berhasil diidentifikasi: `POST /v1/accounts/login`
- Endpoint login memvalidasi field `keyLogin` dan `recaptcha`
- Format `keyLogin` masih belum diketahui
- Login kemungkinan tidak bisa diotomatisasi penuh tanpa menangani recaptcha

### EMISGTK
- Login page: `https://dev-emisgtk.kemenag.go.id/login`
- Mengambil SSO signal dari `https://api-emis.kemenag.go.id/v1/accounts/sso/signal`
- Callback SSO: `POST /akun/sso/callback/` dengan field `sso_token`
- Token contoh yang sebelumnya diberikan gagal saat diuji, sehingga kemungkinan expired atau butuh sesi/cookie lain

### SIMPATIKA
- Belum dianalisa teknis
- Perlu verifikasi model login, captcha/OTP, dan tugas prioritas

### PDUM
- Disebut login via SSO EMIS
- Belum dianalisa teknis
- Potensial sangat tergantung stabilitas sesi EMIS

## Strategi otomasi yang masuk akal
1. Petakan login dan sesi
2. Bedakan full automation vs semi-automation
3. Khusus sistem bercaptcha, buat checkpoint manual
4. Dokumentasikan task per menu, bukan hanya login
5. Dahulukan tugas yang paling sering dan paling menyita waktu

## Prioritas kerja saat ini
1. EMIS
2. EMISGTK
3. PDUM
4. SIMPATIKA
5. VERVALPD
6. RDM

## Fokus bisnis awal
### Paling penting
- Input jadwal mengajar
- Monitoring siswa dan guru
- Cek data siswa

### Sistem vs tugas
- **EMIS**: monitoring siswa dan guru, input jadwal mengajar di rombongan belajar
- **EMISGTK**: input jadwal mengajar
- **PDUM**: cek data siswa
- **SIMPATIKA**: input jadwal mengajar, absensi guru, akses akun PTK

## Hambatan bisnis paling terasa saat ini
- Input jadwal mengajar adalah pain point utama, terutama di EMIS dan EMISGTK.

## Workflow lintas sistem yang sudah diketahui
- **SIMPATIKA -> EMISGTK**
- Workflow lain akan ditambahkan kemudian.

## Dugaan arsitektur kerja nantinya
- EMIS sebagai akar identitas / sumber SSO
- EMISGTK dan PDUM sebagai turunan alur SSO tertentu
- SIMPATIKA bisa jadi jalur terpisah atau semi-terpisah

## Risiko utama
- captcha
- perubahan UI/frontend
- token SSO pendek umur hidupnya
- ketergantungan browser session aktif
