# operator_MA blueprint

Folder induk untuk semua analisa, eksperimen, dokumentasi, dan otomatisasi situs kerja operator MA.

## Tujuan
- Menjadi pusat kerja yang rapi untuk EMIS, EMISGTK, SIMPATIKA, dan PDUM.
- Menyimpan hasil analisa teknis agar sesi berikutnya tidak mulai dari nol.
- Menjadi dasar untuk alur kerja otomatis lintas situs.

## Struktur
- `shared/` → konteks bersama, glossary, kredensial-map non-sensitif, catatan lintas sistem
- `EMIS/` → analisa dan otomasi EMIS
- `EMISGTK/` → analisa dan otomasi EMISGTK
- `SIMPATIKA/` → analisa dan otomasi SIMPATIKA
- `PDUM/` → analisa dan otomasi PDUM
- `workflows/` → alur kerja lintas sistem dan SOP harian

## Aturan kerja
- Simpan analisa teknis di folder `research/`
- Simpan script, selector, request pattern, dan eksperimen runnable di `automation/`
- Simpan catatan operasional manusia di `notes/`
- Untuk semua tugas yang memakai jadwal, reminder, cron, atau pengiriman berbasis waktu yang sudah ditentukan operator, gunakan zona waktu **WIB / Asia/Jakarta** sebagai default, kecuali operator meminta zona waktu lain secara eksplisit.
- Jika menulis jadwal di dokumen atau mengonfigurasi scheduler, tulis dan setel waktunya langsung dengan patokan **WIB / Asia/Jakarta** agar tidak bergeser dari kebiasaan operator.
- Update `MEMORY.md` jika ada keputusan penting jangka panjang
- Update `TOOLS.md` jika ada detail alat/lingkungan yang perlu diingat

## Link konteks
- `TOOLS.md` → symlink ke root workspace
- `MEMORY.md` → symlink ke root workspace

## Deliverable yang diharapkan nanti
- Peta login tiap sistem
- Peta alur SSO antar sistem
- SOP harian operator MA
- Daftar tugas yang bisa dan tidak bisa diotomatisasi
- Blueprint selector / endpoint / request pattern untuk tiap situs
