# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.

## What Goes Here

Things like:

- Camera names and locations
- SSH hosts and aliases
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

---

Add whatever helps you do your job. This is your cheat sheet.

## Workspace Conventions

### Meta Ads Manager
- Folder kerja utama Meta Ads Manager: `/home/msppmh/.openclaw/workspace/meta_ads_manager`
- Draft skill lokal Meta Ads Manager: `/home/msppmh/.openclaw/workspace/skills/meta-ads-manager`
- Saat mengerjakan proyek Meta Ads Manager, default masuk dan beroperasi di folder `meta_ads_manager/`
- Setiap modul Meta Ads Manager harus punya `blueprint.md`, `PRD.md`, dan symlink ke `TOOLS.md` + `MEMORY.md`
