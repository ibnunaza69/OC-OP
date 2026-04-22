import type { FastifyPluginAsync } from 'fastify';
import { loadEnv } from '../../00-foundation/src/config/env.js';
import { AuditTrail } from '../../00-foundation/src/audit/index.js';
import { KieImageGeneratorService } from './service.js';
import { kieImageJobRequestSchema } from './schemas.js';

const routes: FastifyPluginAsync = async (app) => {
  const env = loadEnv();
  const audit = new AuditTrail(env, app.log as any);
  const service = new KieImageGeneratorService(env, app.log as any, audit);

  app.get('/health', async () => service.health());

  app.post('/execute', async (request, reply) => {
    const input = kieImageJobRequestSchema.parse(request.body ?? {});
    const result = await service.execute(input);
    return reply.send(result);
  });
};

export default routes;
