import { AuditTrail } from '../../00-foundation/src/audit/index.js';
import type { CopyDraftRequestSchema } from './schemas.js';

export class CopywritingLabService {
  constructor(private readonly env: any, private readonly logger: any, private readonly audit: AuditTrail) {}

  async health() {
    return { module: '06-copywriting-lab', ready: true, description: 'Copy generation and review workspace' };
  }

  async execute(input: CopyDraftRequestSchema) {
    await this.audit.log({
      actorType: 'system',
      actorId: 'module:06-copywriting-lab',
      operation: 'sync',
      resource: 'copywriting',
      resourceId: input.targetId ?? input.adAccountId,
      module: '06-copywriting-lab',
      payload: input,
    });

    return {
      module: '06-copywriting-lab',
      accepted: true,
      summary: 'copy generation, review, versioning, rubric, reusable creative workspace',
      input,
      needsProviderIntegration: false,
    };
  }
}
