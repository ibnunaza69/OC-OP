import { drizzle } from 'drizzle-orm/postgres-js';
import postgres from 'postgres';
import type { AppLogger } from '../config/logger.js';
import type { Env } from '../config/env.js';

let _client: ReturnType<typeof postgres> | null = null;
let _drizzle: ReturnType<typeof drizzle> | null = null;

export function getDbClient(env: Env) {
  if (_client) return _client;
  _client = postgres(env.DATABASE_URL, {
    max: 20,
    idle_timeout: 20,
    connect_timeout: 10,
    ssl: env.APP_ENV === 'production' ? 'require' : false,
    transform: {
      undefined: null,
    },
  });
  return _client;
}

export function getDb(env: Env, logger: AppLogger) {
  if (_drizzle) return _drizzle;
  _drizzle = drizzle(getDbClient(env), {
    logger: env.APP_ENV === 'development',
  });
  return _drizzle;
}

export async function closeDb(logger: AppLogger) {
  if (_client) {
    await _client.end();
    _client = null;
    _drizzle = null;
    logger.info('Database connection closed');
  }
}
