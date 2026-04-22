// Worker entry point — processes pg-boss jobs
import { loadEnv } from '../config/env.js';
import { createLogger } from '../config/logger.js';
import { startQueue, stopQueue } from './index.js';

const env = loadEnv();
const logger = createLogger(env);

async function bootstrap() {
  const boss = await startQueue(env, logger);

  // ── Register handlers ───────────────────────────────────────────────────────
  // Modules register their job handlers here:
  // boss.work('campaign:sync', { teamSize: 3 }, async (job) => { ... });
  // boss.work('kie-image:generate', { teamSize: 2, retryBackoff: true }, async (job) => { ... });

  // ── Graceful shutdown ──────────────────────────────────────────────────────
  const signals: NodeJS.Signals[] = ['SIGINT', 'SIGTERM'];
  for (const sig of signals) {
    process.on(sig, async () => {
      logger.info({ sig }, 'Worker shutdown signal received');
      await stopQueue(logger);
      process.exit(0);
    });
  }

  logger.info('Worker started — waiting for jobs');
}

bootstrap().catch((err) => {
  logger.fatal({ err }, 'Worker bootstrap failed');
  process.exit(1);
});
