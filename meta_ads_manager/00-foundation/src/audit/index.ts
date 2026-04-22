import { nanoid } from 'nanoid';
import type { Env } from '../config/env.js';
import { auditLog } from '../db/schema.js';
import { getDb } from '../db/index.js';

export type ActorType = 'user' | 'system' | 'api_key' | 'webhook' | 'cron';
export type Operation =
  | 'create' | 'update' | 'delete' | 'submit' | 'approve' | 'reject'
  | 'start' | 'stop' | 'pause' | 'resume' | 'sync' | 'retry';

export interface AuditEntry {
  actorType: ActorType;
  actorId: string;
  actorLabel?: string;
  operation: Operation;
  resource: string;
  resourceId: string;
  module: string;
  payload?: Record<string, unknown>;
  diff?: Record<string, { before: unknown; after: unknown }>;
  result?: Record<string, unknown>;
  status?: 'ok' | 'error';
  meta?: Record<string, unknown>;
}

export class AuditTrail {
  private logger: any;
  private env: Env;

  constructor(env: Env, logger: any) {
    this.env = env;
    this.logger = logger;
  }

  async log(entry: AuditEntry): Promise<string> {
    const traceId = nanoid();
    const db = getDb(this.env, this.logger);

    try {
      await db.insert(auditLog).values({
        traceId,
        actorType: entry.actorType,
        actorId: entry.actorId,
        actorLabel: entry.actorLabel ?? null,
        operation: entry.operation,
        resource: entry.resource,
        resourceId: entry.resourceId,
        module: entry.module,
        payload: entry.payload ?? {},
        diff: entry.diff ?? null,
        result: entry.result ?? null,
        status: entry.status ?? 'ok',
        meta: entry.meta ?? null,
      });

      this.logger.debug({
        traceId,
        operation: entry.operation,
        resource: entry.resource,
        resourceId: entry.resourceId,
      }, 'audit logged');
    } catch (err) {
      // Never let audit failure break the main flow
      this.logger.error({ err, traceId }, 'failed to write audit log');
    }

    return traceId;
  }

  async logAsync(entry: AuditEntry): Promise<void> {
    // Fire-and-forget, non-blocking
    this.log(entry).catch(() => {});
  }
}
