import { AuditTrail } from '../../00-foundation/src/audit/index.js';
import type { ManageCampaignMutationSchema } from './schemas.js';

export class ManageCampaignsService {
  constructor(private readonly env: any, private readonly logger: any, private readonly audit: AuditTrail) {}

  async health() {
    return { module: '01-manage-campaigns', ready: true, description: 'Campaign tree orchestration' };
  }

  async execute(input: ManageCampaignMutationSchema) {
    await this.audit.log({
      actorType: 'system',
      actorId: 'module:01-manage-campaigns',
      operation: 'sync',
      resource: 'campaigns',
      resourceId: input.targetId ?? input.adAccountId,
      module: '01-manage-campaigns',
      payload: input,
    });

    return {
      module: '01-manage-campaigns',
      accepted: true,
      summary: 'create/update/sync campaign, ad set, ad, duplicate flows, promotability checks, rollback guidance',
      input,
      needsProviderIntegration: true,
    };
  }
}
