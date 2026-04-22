import { pgTable, uuid, text, timestamp, jsonb, pgEnum } from 'drizzle-orm/pg-core';
import { sql } from 'drizzle-orm';

const idCol = () => uuid('id').primaryKey().defaultRandom();

// --- Enums ---
export const jobStatusEnum = pgEnum('job_status', [
  'pending', 'running', 'completed', 'failed', 'cancelled',
]);

export const actorTypeEnum = pgEnum('actor_type', [
  'user', 'system', 'api_key', 'webhook', 'cron',
]);

export const operationEnum = pgEnum('operation', [
  'create', 'update', 'delete', 'submit', 'approve', 'reject',
  'start', 'stop', 'pause', 'resume', 'sync', 'retry',
]);

// --- Core Tables ---

/**
 * Audit trail — every write operation is logged here.
 */
export const auditLog = pgTable('audit_log', {
  id: idCol(),
  traceId: text('trace_id').notNull().default(sql`nanoid()`),
  timestamp: timestamp('timestamp', { withTimezone: true }).notNull().defaultNow(),
  actorType: actorTypeEnum('actor_type').notNull(),
  actorId: text('actor_id').notNull(),
  actorLabel: text('actor_label'),           // nullable
  operation: operationEnum('operation').notNull(),
  resource: text('resource').notNull(),
  resourceId: text('resource_id').notNull(),
  module: text('module').notNull(),
  payload: jsonb('payload').notNull().default('{}'),
  diff: jsonb('diff'),                      // nullable
  result: jsonb('result'),                  // nullable
  status: text('status').notNull().default('ok'),
  meta: jsonb('meta'),                       // nullable
});

// --- pg-boss state shadow ---
export const jobState = pgTable('job_state', {
  id: idCol(),
  name: text('name').notNull(),
  jobId: text('job_id').notNull().unique(),
  status: jobStatusEnum('status').notNull(),
  input: jsonb('input').default('{}'),
  output: jsonb('output'),                  // nullable
  error: jsonb('error'),                    // nullable
  runAt: timestamp('run_at', { withTimezone: true }).notNull().defaultNow(),
  startedAt: timestamp('started_at', { withTimezone: true }),  // nullable
  completedAt: timestamp('completed_at', { withTimezone: true }), // nullable
  createdBy: text('created_by'),            // nullable
  meta: jsonb('meta'),                      // nullable
});

// --- Credential state (metadata only — no secrets stored here) ---
export const credentialState = pgTable('credential_state', {
  id: idCol(),
  provider: text('provider').notNull(),
  credentialKey: text('credential_key').notNull().unique(),
  label: text('label').notNull(),
  status: text('status').notNull().default('unknown'),
  lastValidatedAt: timestamp('last_validated_at', { withTimezone: true }), // nullable
  lastUsedAt: timestamp('last_used_at', { withTimezone: true }),           // nullable
  expiresAt: timestamp('expires_at', { withTimezone: true }),               // nullable
  meta: jsonb('meta'),                      // nullable
});
