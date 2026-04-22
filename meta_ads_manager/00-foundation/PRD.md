# PRD — 00-foundation

## Purpose
Auth, config, database, queue, logging, contracts, audit trail, credential-state, and shared provider plumbing.

## Status
✅ Core implementation done. Schema, server, worker, audit trail, auth, contracts all wired up.

## What's built
- **Config**: Zod-validated env, Pino logger with dev pretty-print
- **Database**: PostgreSQL via `postgres` + Drizzle ORM, 3 core tables
- **Queue**: pg-boss integrated with Pino logging
- **Audit**: Fire-and-forget audit trail that never blocks main flow
- **Auth**: Role/permission matrix, JWT-compatible schemas
- **Contracts**: Zod schemas for Meta Ads entities, KIE Image, budget alerts
- **Server**: Fastify with CORS, Helmet, JWT, Swagger (dev), graceful shutdown
- **Worker**: Separate process for async job handling

## Open questions
- Meta Ads access token & credentials: belum ada vault — perlu strategi penyimpanan secret
- Caddy config: perlu template untuk reverse proxy
- Systemd unit: perlu template untuk deployment
