# Blueprint — 00-foundation

Auth, config, database, queue, logging, contracts, audit trail, credential-state, and shared provider plumbing.

## Implemented

### Config
- `src/config/env.ts` — Zod schema validation, loaded at startup
- `src/config/logger.ts` — Pino logger with dev/prod transport

### Database
- `src/db/schema.ts` — Drizzle schema: `audit_log`, `job_state`, `credential_state`
- `src/db/index.ts` — PostgreSQL connection pool via `postgres`, singleton drizzle instance
- `src/db/migrations/meta_ads_manager.sql` — raw SQL migration (also used as drizzle template)

### Queue
- `src/queue/index.ts` — pg-boss wrapper with logger integration, start/stop lifecycle
- `src/queue/worker.ts` — standalone worker entry point

### Audit Trail
- `src/audit/index.ts` — `AuditTrail` class, sync + async fire-and-forget logging, never blocks main flow

### Auth
- `src/auth/index.ts` — User/API key/JWT schemas, role/permission matrix (owner/admin/operator/viewer)

### Contracts
- `src/contracts/index.ts` — Zod schemas: MetaCampaign, MetaAdSet, MetaAd, KieImageGenerate, BudgetAlert, JobInput

### API Server
- `src/server.ts` — Fastify with CORS, Helmet, JWT, Swagger (dev only), graceful shutdown

### Root workspace
- `package.json` — npm workspaces, root scripts
- `tsconfig.base.json` — shared TypeScript config
- `drizzle.config.ts` — Drizzle Kit config
- `.env.example` — env template

## Shared
- `shared/src/index.ts` — re-exports contracts + auth types for other modules

## TODO
- [ ] Meta Ads provider client (`src/providers/meta-ads.ts`)
- [ ] KIE Image provider client (`src/providers/kie-image.ts`)
- [ ] Caddy reverse-proxy config
- [ ] systemd unit file
- [ ] API auth middleware (Fastify plugin)
- [ ] Rate limiting
