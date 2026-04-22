import { AuditTrail } from '../../00-foundation/src/audit/index.js';
import type { DeliveryStateMutationSchema } from './schemas.js';

export class StartStopAdsService {
  constructor(private readonly env: any, private readonly logger: any, private readonly audit: AuditTrail) {}

  async health() {
    return { module: '03-start-stop-ads', ready: true, description: 'Pause/unpause campaign tree' };
  }

  async execute(input: DeliveryStateMutationSchema) {
    await this.audit.log({
      actorType: 'system',
      actorId: 'module:03-start-stop-ads',
      operation: 'sync',
      resource: 'delivery-control',
      resourceId: input.targetId ?? input.adAccountId,
      module: '03-start-stop-ads',
      payload: input,
    });

    return {
      module: '03-start-stop-ads',
      accepted: true,
      summary: 'pause/unpause flows for campaign, ad set, and ad with readiness checks',
      input,
      needsProviderIntegration: true,
    };
  }
}
