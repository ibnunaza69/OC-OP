# shared blueprint

Folder untuk konteks yang dipakai bersama oleh semua sistem operator MA.

## Isi yang sebaiknya masuk sini
- Kamus istilah: lembaga, PTK, siswa, rombel, mapel, jadwal, verval, sinkronisasi
- Peta identitas akun lintas sistem
- Catatan hubungan antar situs
- Daftar browser behavior, captcha, SSO dependency, dan hambatan umum
- Checklist keamanan operasional

## File yang nanti berguna
- `systems-overview.md`
- `credential-map.md` (jangan simpan sembarangan; redaksi seperlunya)
- `common-troubleshooting.md`
- `session-assumptions.md`

## Fokus analisa
- Mana sistem yang standalone
- Mana sistem yang bergantung ke SSO EMIS
- Mana yang butuh browser interaktif
- Mana yang realistis untuk full automation vs semi-automation
