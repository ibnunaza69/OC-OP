import PGBoss from 'pg-boss';
import type { AppLogger } from '../config/logger.js';
import type { Env } from '../config/env.js';

let _boss: PGBoss | null = null;

export async function getQueue(env: Env, logger: AppLogger): Promise<PGBoss> {
  if (_boss) return _boss;

  const boss = new PGBoss(env.DATABASE_URL);

  boss.on('error', (err: unknown) => logger.error({ err }, 'pg-boss error'));

  _boss = boss;
  return boss;
}

export async function startQueue(env: Env, logger: AppLogger): Promise<PGBoss> {
  const boss = await getQueue(env, logger);
  await boss.start();
  logger.info('pg-boss started');
  return boss;
}

export async function stopQueue(logger: AppLogger) {
  if (_boss) {
    await _boss.stop();
    _boss = null;
    logger.info('pg-boss stopped');
  }
}

export { PGBoss };
