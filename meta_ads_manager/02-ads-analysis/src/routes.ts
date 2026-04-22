import type { FastifyPluginAsync } from 'fastify';
import { loadEnv } from '../../00-foundation/src/config/env.js';
import { AuditTrail } from '../../00-foundation/src/audit/index.js';
import { AdsAnalysisService } from './service.js';
import { adsAnalysisQuerySchema } from './schemas.js';

const routes: FastifyPluginAsync = async (app) => {
  const env = loadEnv();
  const audit = new AuditTrail(env, app.log as any);
  const service = new AdsAnalysisService(env, app.log as any, audit);

  app.get('/health', async () => service.health());

  app.post('/execute', async (request, reply) => {
    const input = adsAnalysisQuerySchema.parse(request.body ?? {});
    const result = await service.execute(input);
    return reply.send(result);
  });

  app.post('/summarize', async (request, reply) => {
    const body = request.body as { snapshots?: Array<{ spend:number; clicks:number; impressions:number; purchases?:number; revenue?:number }> };
    const { summarizeSnapshots } = await import('./service.js');
    return reply.send(summarizeSnapshots(body.snapshots ?? []));
  });
};

export default routes;
