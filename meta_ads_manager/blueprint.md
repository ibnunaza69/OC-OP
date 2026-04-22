# Blueprint — Meta Ads Manager Workspace

## Objective
Workspace internal untuk membangun skill dan sistem operasi **Meta Ads Manager** yang ringan, terstruktur, dan aman di server ini.

## Working rule
- Semua pekerjaan Meta Ads harus beroperasi dari folder ini: `meta_ads_manager/`
- Setiap modul punya dokumen minimum: `blueprint.md`, `PRD.md`, symlink `TOOLS.md`, symlink `MEMORY.md`
- Skill `meta-ads-manager` harus mengarahkan agent masuk ke folder ini sebelum bekerja
- Jangan simpan secret mentah di dokumen workspace

## Architecture
- Bentuk aplikasi: **modular monolith**
- Runtime utama: **Node.js 22 + TypeScript + Fastify + PostgreSQL + pg-boss**
- Dashboard internal berjalan di service API yang sama
- Worker terpisah dari API process

## Module map
- `00-foundation/`
- `01-manage-campaigns/`
- `02-ads-analysis/`
- `03-start-stop-ads/`
- `04-budget-control/`
- `05-kie-image-generator/`
- `06-copywriting-lab/`
- `07-rules-management/`
- `08-video-generator/`
- `09-dashboard-monitoring/`

## Shared support folders
- `shared/` → kontrak umum, template, util bersama
- `workflows/` → SOP lintas-modul dan urutan kerja
- `research/` → catatan referensi API/provider
- `notes/` → observasi operasional harian
- `decisions/` → ADR / keputusan arsitektur
- `state/` → script kecil, checker, state dumps non-sensitive
- `assets/` → template/asset non-secret
- `docs/` → dokumentasi workspace tambahan
