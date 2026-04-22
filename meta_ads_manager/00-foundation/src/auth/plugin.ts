import fp from 'fastify-plugin';
import type { FastifyRequest } from 'fastify';

declare module 'fastify' {
  interface FastifyRequest {
    currentActor?: { id: string; type: 'user' | 'api_key' | 'system'; role?: string };
  }
}

export default fp(async (app) => {
  app.decorateRequest('currentActor', undefined);
  app.addHook('preHandler', async (request: FastifyRequest) => {
    request.currentActor = { id: 'system-dev', type: 'system', role: 'owner' };
  });
});
