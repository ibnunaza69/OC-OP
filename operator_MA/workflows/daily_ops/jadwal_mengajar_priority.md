# Prioritas workflow: jadwal mengajar

## Kenapa ini prioritas
Dari jawaban Tuan, titik kerja yang paling sering dan paling menyebalkan ada pada **input jadwal mengajar**, terutama di:
- EMIS
- EMISGTK
- SIMPATIKA

## Tujuan jangka pendek
- Pahami langkah manual input jadwal mengajar di tiap sistem
- Cari bagian yang repetitif dan bisa dipercepat
- Pisahkan langkah yang butuh keputusan manusia vs langkah mekanis

## Strategi implementasi
1. Petakan langkah manual per sistem
2. Bandingkan field yang mirip antar sistem
3. Cari kemungkinan template data tunggal
4. Rancang semi-automation dulu
5. Naikkan ke submit otomatis jika alur sudah stabil

## Info yang masih dibutuhkan
Untuk **EMIS**, **EMISGTK**, dan **SIMPATIKA**, Conan butuh:
- halaman/menu tepat untuk input jadwal
- field apa saja yang harus diisi
- apakah bisa copy dari data sebelumnya
- apakah ada validasi bentrok/jam/guru/mapel
- output suksesnya seperti apa
