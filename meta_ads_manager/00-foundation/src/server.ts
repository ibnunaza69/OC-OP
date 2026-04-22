import Fastify from 'fastify';
import cors from '@fastify/cors';
import helmet from '@fastify/helmet';
import sensible from '@fastify/sensible';
import jwt from '@fastify/jwt';

import { loadEnv } from './config/env.js';
import { createLogger } from './config/logger.js';
import { startQueue, stopQueue } from './queue/index.js';
import { closeDb } from './db/index.js';
import authPlugin from './auth/plugin.js';

const env = loadEnv();
const logger = createLogger(env);

const app = Fastify({
  logger,
  genReqId: () => crypto.randomUUID(),
});

async function bootstrap() {
  // ── Plugins ────────────────────────────────────────────────────────────────
  await app.register(helmet);
  await app.register(cors, {
    origin: env.APP_ENV === 'production' ? ['https://meta-ads-manager.example.com'] : true,
    credentials: true,
  });
  await app.register(sensible);
  await app.register(jwt, {
    secret: env.JWT_SECRET,
    sign: { expiresIn: env.JWT_EXPIRES_IN },
  });
  await app.register(authPlugin);

  if (env.APP_ENV === 'development') {
    const { default: swagger } = await import('@fastify/swagger');
    const { default: swaggerUi } = await import('@fastify/swagger-ui');
    await app.register(swagger, {
      swagger: {
        info: {
          title: 'Meta Ads Manager API',
          version: '0.1.0',
          description: 'Internal API for Meta Ads Manager',
        },
      },
    });
    await app.register(swaggerUi, { routePrefix: '/docs' });
  }

  // ── Health check ───────────────────────────────────────────────────────────
  app.get('/health', async () => ({ status: 'ok', ts: new Date().toISOString() }));

  // ── Register routes ───────────────────────────────────────────────────────
  await app.register((await import('../../01-manage-campaigns/src/routes.js')).default, { prefix: '/api/campaigns' });
  await app.register((await import('../../02-ads-analysis/src/routes.js')).default, { prefix: '/api/analysis' });
  await app.register((await import('../../03-start-stop-ads/src/routes.js')).default, { prefix: '/api/delivery-control' });
  await app.register((await import('../../04-budget-control/src/routes.js')).default, { prefix: '/api/budget' });
  await app.register((await import('../../05-kie-image-generator/src/routes.js')).default, { prefix: '/api/kie-image' });
  await app.register((await import('../../06-copywriting-lab/src/routes.js')).default, { prefix: '/api/copywriting' });
  await app.register((await import('../../07-rules-management/src/routes.js')).default, { prefix: '/api/rules' });
  await app.register((await import('../../08-video-generator/src/routes.js')).default, { prefix: '/api/video' });
  await app.register((await import('../../09-dashboard-monitoring/src/routes.js')).default, { prefix: '/api/dashboard' });

  // ── Graceful shutdown ──────────────────────────────────────────────────────
  const signals: NodeJS.Signals[] = ['SIGINT', 'SIGTERM'];
  for (const sig of signals) {
    process.on(sig, async () => {
      logger.info({ sig }, 'Shutdown signal received');
      await app.close();
      await stopQueue(logger);
      await closeDb(logger);
      process.exit(0);
    });
  }

  // ── Start ──────────────────────────────────────────────────────────────────
  await startQueue(env, logger);
  await app.listen({ port: env.APP_PORT, host: env.APP_HOST });
  logger.info({ port: env.APP_PORT }, 'Server started');
}

bootstrap().catch((err) => {
  logger.fatal({ err }, 'Bootstrap failed');
  process.exit(1);
});
