# Info yang masih Conan butuhkan dari Tuan

Agar folder ini benar-benar siap jadi basis otomasi, Conan masih butuh beberapa info:

## 1) Prioritas kerja
- Dari 4 sistem ini, mana yang paling penting dulu?
- Urutkan kalau bisa: EMIS / EMISGTK / SIMPATIKA / PDUM

## 2) Tugas nyata yang paling sering
Untuk masing-masing sistem, tugas apa yang paling sering Tuan kerjakan?
Contoh:
- cek data lembaga
- input / edit data guru
- cek jadwal
- verval mapel
- sinkronisasi
- cetak / ekspor laporan

## 3) Workflow lintas sistem
Apakah ada pekerjaan yang selalu berurutan? Misal:
- login EMIS -> buka PDUM
- cek EMISGTK -> salin data ke sistem lain
- ambil data dari satu situs -> input ke situs lain

## 4) Hambatan terbesar
Bagian mana yang paling bikin lama atau menyebalkan?
- captcha
- loading lama
- banyak klik berulang
- data harus dicocokkan manual
- menu susah dicari

## 5) Batas otomatisasi
Conan perlu tahu batas aman versi Tuan:
- boleh bantu login otomatis penuh?
- atau login tetap manual, lalu Conan lanjut setelah sesi aktif?
- boleh melakukan submit/perubahan data, atau hanya bantu navigasi dan analisa?

## 6) Browser / device kebiasaan kerja
- biasanya Tuan kerja pakai browser apa?
- desktop atau HP?
- ada browser/profil khusus untuk kerja operator atau tidak?

## 7) SIMPATIKA dan PDUM detail
- halaman login tepatnya seperti apa?
- ada captcha / OTP / verifikasi tambahan?
- setelah login, menu mana yang paling sering dibuka?

## 8) Output yang Tuan inginkan
Hasil akhir otomasi ini mau seperti apa?
- kumpulan SOP rapi
- script bantu semi-otomatis
- bot/checklist harian
- sistem kerja langkah demi langkah
- otomasi penuh untuk tugas tertentu
