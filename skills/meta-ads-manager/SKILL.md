---
name: meta-ads-manager
description: Use when creating, organizing, documenting, or implementing the Meta Ads Manager workspace or modular monolith project. Triggers on requests about Meta Ads internal tooling, campaign operations workspace, Meta Marketing API, KIE image generation integration, ads analysis, budget control, rule management, dashboard planning, or when asked to work inside the meta_ads_manager folder.
---

# Meta Ads Manager

Always operate from `/home/msppmh/.openclaw/workspace/meta_ads_manager` unless the user explicitly asks otherwise.

## Default behavior
- Start by reading:
  - `meta_ads_manager/blueprint.md`
  - `meta_ads_manager/PRD.md`
  - `meta_ads_manager/TECHSTACK.md`
- If the task is module-specific, then read that module's `blueprint.md` and `PRD.md`.
- Keep all new files, notes, scripts, and docs inside `meta_ads_manager/`.
- Do not store secrets or raw tokens in docs.
- Update `/home/msppmh/.openclaw/workspace/TOOLS.md` when you learn stable local setup facts.
- Update `/home/msppmh/.openclaw/workspace/MEMORY.md` when the user makes durable decisions worth remembering.

## Module map
- `00-foundation`
- `01-manage-campaigns`
- `02-ads-analysis`
- `03-start-stop-ads`
- `04-budget-control`
- `05-kie-image-generator`
- `06-copywriting-lab`
- `07-rules-management`
- `08-video-generator`
- `09-dashboard-monitoring`

## When structure work is requested
1. Keep the folder layout clean and shallow.
2. Ensure each module has `blueprint.md`, `PRD.md`, `TOOLS.md`, and `MEMORY.md`.
3. Put cross-cutting notes in `shared/`, `workflows/`, `research/`, `notes/`, or `decisions/` instead of scattering files.
4. If requirements are unclear, add them to `meta_ads_manager/questions_for_tuan.md` and ask concise follow-up questions.

## References
Read only what is needed:
- `references/blueprint-source.md`
- `references/prd-source.md`
- `references/techstack-source.md`
