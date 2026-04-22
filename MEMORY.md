# MEMORY.md

Memori jangka panjang Conan untuk workspace ini.

- Gunakan file ini untuk menyimpan keputusan penting, pola kerja, dan konteks jangka panjang.
- Jangan simpan rahasia sensitif tanpa alasan yang jelas.

## Preferensi kerja operator_MA
- Tuan mengizinkan Conan membantu otomasi sampai tahap **submit data**.
- Browser kerja utama Tuan: **Chrome / Edge**.
- Perangkat kerja utama: **desktop / HP**.
- Prioritas sistem operator_MA saat ini: 1) EMIS, 2) EMISGTK, 3) PDUM, 4) SIMPATIKA, 5) VERVALPD, 6) RDM.
- Tugas paling menyita di EMIS dan EMISGTK: input jadwal mengajar.
- Di EMIS, tugas umum: monitoring siswa/guru dan input jadwal mengajar di rombongan belajar.
- Di SIMPATIKA, menu penting: absensi guru dan jadwal mengajar; login PTK memakai akun masing-masing PTK dari admin.
- Link login SIMPATIKA yang sedang dipakai Tuan: `https://paspor.siap-online.com/cas/login?&service=https://simpadamu.siap.web.id/20284721`.
- Workflow lintas sistem awal yang sudah disebut: SIMPATIKA -> EMISGTK.
- VERVALPD yang akan dianalisa: `https://sso.data.kemendikdasmen.go.id/sys/login`; fokus awal: cek residu dan perbaikan data; pain point: NISN ganda.
- RDM yang akan dianalisa: `https://rdm.ma-minhajulhaq.sch.id`; fokus awal: input nilai dan input data mengajar guru; pain point: input nilai manual.

## Preferensi kerja Meta Ads Manager
- Tuan ingin dibuatkan skill **Meta Ads Manager** dengan folder kerja yang rapi dan konsisten.
- Folder kerja utama Meta Ads Manager ditetapkan di: `/home/msppmh/.openclaw/workspace/meta_ads_manager`.
- Conan harus beroperasi di dalam folder itu saat mengerjakan tugas Meta Ads Manager, kecuali Tuan meminta lain.
- Draft skill lokal saat ini disimpan di: `/home/msppmh/.openclaw/workspace/skills/meta-ads-manager`.
- Struktur awal Meta Ads Manager mengikuti modular monolith dengan modul `00-foundation` sampai `09-dashboard-monitoring`.
- Setiap modul Meta Ads Manager harus memiliki `blueprint.md`, `PRD.md`, serta shortcut/symlink ke `TOOLS.md` dan `MEMORY.md`.
- Stack utama yang dipatok untuk Meta Ads Manager: Node.js 22, TypeScript, Fastify, PostgreSQL, Drizzle, pg-boss, Pino, Zod, systemd, dan Caddy.
- Prinsip penting yang perlu diingat: Meta Ads sebagai source of truth; KIE.ai hanya untuk image generation/editing; semua write provider wajib punya audit trail; auth failure harus stop-and-ask-owner; dan jangan simpan secret mentah di dokumen workspace.
