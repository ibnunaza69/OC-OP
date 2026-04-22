# EMIS automation blueprint

Fokus: script dan eksperimen runnable untuk mempercepat pekerjaan operator di EMIS.

## Kandidat isi
- script cek health login
- script verifikasi session aktif
- util untuk menyimpan artifact HTML/JSON hasil inspeksi
- wrapper semi-otomatis untuk tugas rutin

## Prinsip
- Jangan hardcode rahasia ke script umum
- Pisahkan data sensitif dari logika
- Simpan log percobaan yang ringkas
- Jangan langsung otomatisasi aksi destruktif tanpa checkpoint

## Outcome yang diincar
- login-check
- sso-check
- session-inspector
- page-task templates
